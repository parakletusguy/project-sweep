# ParaLearn CBT integration boundary

SWEEP uses ParaLearn CBT as the authoritative source of assessment results.
The built-in course quiz remains available only as a historical, non-authoritative
record. It cannot complete a course or award a badge.

## Deliberate deployment guardrails

No live ParaLearn URL, workspace API key, or webhook secret is configured in
source control. Empty defaults disable candidate provisioning, reconciliation,
and result processing. A deployment must supply its workspace credentials from
the secret manager before it can make an outbound request.

```text
PARALEARN_API_BASE_URL=https://cbt.pln.ng/api/cbt
PARALEARN_API_KEY=<workspace API key>
PARALEARN_API_KEY_HEADER=Authorization
PARALEARN_API_KEY_PREFIX=Bearer 
PARALEARN_CANDIDATE_PROVISION_PATH=/candidates
PARALEARN_RESULT_PATH_TEMPLATE=/attempts/{attempt_reference}/slip
PARALEARN_ALLOWED_LAUNCH_HOSTS=cbt.pln.ng
PARALEARN_WEBHOOK_SIGNING_SECRET=<workspace webhook secret>
```

The base URL must be supplied by deployment configuration, rather than added as
a source-code default. Never expose either secret to the browser. The documented
HMAC defaults are `x-cbt-signature`, `sha256=`, and `hmac-sha256`.

## Stable SWEEP-to-ParaLearn identifiers

`CourseAssessmentAttempt.id` is a SWEEP UUID. It is sent as both
`externalAttemptId` and `metadata.sweepAttemptId`. Each learner receives one
persisted, opaque `ParaLearnLearnerIdentity.external_id` UUID, sent as
`metadata.sweepLearnerId`. New attempts also have a persisted, opaque
`provider_student_id`, sent as `studentId` and `metadata.sweepCandidateId`.
The hosted provider submission may normalize `metadata.sweepLearnerId` to that
same per-attempt student ID. Results accept either the original learner UUID or
that attempt's exact candidate UUID in this metadata field, never an unrelated
UUID. The persisted attempt owner, exam, external attempt and student ID are
still checked independently. This behavior was observed in a real synthetic
retake on 2026-10-19, not inferred from a mock.
ParaLearn deduplicates candidates within an exam by student ID, so a distinct
per-attempt ID permits genuine retakes while retries reuse the same candidate.
Neither identifier exposes a Django user primary key. Attempts predating this
change keep a null `provider_student_id` and use their original learner UUID;
their records, signed results and credentials are not rewritten.

`Course.paralearn_assessment_id` must contain the ParaLearn `examId` for that
course. ParaLearn's own candidate ID (`cand_…`) and submitted-attempt ID
(`att_…`) are retained separately for audit and reconciliation.

## Candidate provisioning and hosted launch

On the learner's launch action, SWEEP creates a local attempt, then performs an
authenticated request only when the settings above are present:

```http
POST https://cbt.pln.ng/api/cbt/candidates
Authorization: Bearer <workspace API key>
Content-Type: application/json
```

```json
{
  "examId": "<Course.paralearn_assessment_id>",
  "candidateName": "<learner display name>",
  "studentId": "<persisted per-attempt provider-student UUID>",
  "externalAttemptId": "<SWEEP assessment-attempt UUID>",
  "email": "<learner email>",
  "metadata": {
    "sweepLearnerId": "<stable SWEEP learner UUID>",
    "sweepAttemptId": "<SWEEP assessment-attempt UUID>",
    "sweepCandidateId": "<persisted per-attempt provider-student UUID>"
  }
}
```

SWEEP deliberately omits `candidatePin`; ParaLearn generates it. The provider
returns candidate `id` and `launchUrl`. SWEEP validates that the URL is HTTPS
and hosted by an allow-listed ParaLearn host, records only the candidate ID,
then redirects the learner to the returned hosted URL. It never constructs an
SSO URL or persists the candidate PIN.

Launch retry keeps the same local attempt UUID and provider-student UUID, so
ParaLearn can resume the same candidate. A failed launch can be retried without
creating another course attempt. A new attempt gets a new provider-student UUID
and therefore a distinct provider candidate and PIN.

SWEEP never falls back to a manually constructed or raw `/take/<exam-code>`
URL when provisioning is unavailable or fails. Such a launch would omit the
persisted `externalAttemptId` and cannot safely be matched to a signed result,
so it must not complete a course or award a credential. The learner instead
receives a retry action for the saved local attempt.

## Signed final results

Register this endpoint in the ParaLearn workspace:

```text
POST https://<SWEEP host>/courses/paralearn/webhook/
```

SWEEP requires these headers for a completed result:

```http
x-cbt-event: exam.attempt.completed
x-cbt-event-id: evt_…
x-cbt-timestamp: 2026-10-03T07:15:00.000Z
x-cbt-signature: sha256=<HMAC-SHA256 of the exact raw JSON bytes>
```

The signature is checked in constant time against the raw request bytes before
JSON parsing. The signed payload must also contain `event`, `eventId`,
`examId`, `attemptId`, `externalAttemptId`, `studentId`, `status: "SUBMITTED"`,
`percentage`, and `submittedAt`. `eventId` must exactly match the
`x-cbt-event-id` header. `examId`, learner UUID, attempt UUID, and provider
attempt ID are verified against the local attempt before any completion change.

The `x-cbt-event-id` becomes SWEEP's unique event and provider-result key:
identical redeliveries are harmless, while reuse with different raw bytes is
rejected. Candidate PIN, candidate name, and email are removed before the
payload is stored in SWEEP's audit records.

ParaLearn's signed `percentage` is the assessment result. SWEEP applies the
course's published `passing_score` to that verified value, then atomically
updates `CourseProgress` and awards the badge. A local quiz result can never
reach this path.

## Result reconciliation

ParaLearn exposes result slips at:

```text
GET /api/cbt/attempts/{attemptId}/slip
```

Live verification on 2026-10-18 confirmed that the current endpoint requires
ParaLearn's internal `attemptId`; an external SWEEP UUID returns 404. When no
provider ID is known, SWEEP retains the legacy external lookup, then resolves
the internal ID through authenticated `GET /exams/{examId}/monitor`. Resolution
requires the stored provider candidate ID, matching exam and external-attempt
IDs, matching opaque learner UUID, and exactly one participant joined by the
candidate PIN and learner UUID. Names are never identity keys. The PIN is used
transiently and is not persisted. The resulting slip must pass the independent
correlation checks below before a result can be applied. The template is:

```text
PARALEARN_RESULT_PATH_TEMPLATE=/attempts/{attempt_reference}/slip
```

Result slips are authenticated with the workspace API key and are validated
against the same exam, learner UUID, external attempt UUID, and metadata as a
webhook before they can change a local attempt. They follow these transitions:

| Provider status | SWEEP action |
| --- | --- |
| `IN_PROGRESS` or a `404` slip | Keep the attempt pending; never award completion or a badge. |
| `SUBMITTED` | Verify the provider percentage, then apply the course's published passing score and award only if it passes. |
| `DISQUALIFIED` | Store an immutable terminal `Disqualified` state for examiner review; never award completion or a badge. |

Result-slip payloads receive the same candidate PIN, name, and email redaction
as webhooks. A later signed webhook for an already reconciled identical result
is retained for audit without repeating completion or badge work.

## Operational checklist

1. Create or select each ParaLearn exam and put its `examId` in the matching
   SWEEP course's `paralearn_assessment_id`.
2. Put the workspace key and webhook secret in the deployment secret manager.
3. Configure the exact base URL, launch-host allow list, and webhook URL above.
4. Provision a clearly labelled synthetic candidate through SWEEP, start and
   submit a real provider attempt, and confirm the provider's signed result is
   received. Verify the authenticated slip and missed-webhook resolution too.
   Test passing-score/badge rules in an isolated test database; do not fabricate
   provider events or award credentials to real learners for verification.
5. Keep the integration disabled whenever workspace credentials or signing
   details are unavailable.

## Disasters and Conflict school-final pilot

The six-course DCS curriculum uses a separate school-final attempt, review
history and receipt for each signed result event. The standard course webhook
also receives school events. Submission records the attempt without a score.
The graded event records the result, which remains provisional until an
examiner attests the marking and a different staff member approves it.
Conflicting signed grades hold eligibility for review. An assigned moderator
can reconcile an unambiguous latest ParaLearn grade from the attempt's review
page and record the evidence reference. If the latest deliveries disagree
at the same timestamp, obtain a new signed grade from ParaLearn. Reconciliation
records the accepted event and requires fresh examiner attestation and
independent moderation before the result can count again.

Use an isolated database for the synthetic pilot. Check which database the
preview uses before applying migrations or binding its six course exams.
If the pilot uses the shared ParaLearn workspace, keep its webhook registered
at `https://sweepacademy.org/courses/paralearn/webhook/`. SWEEP can relay only
the events tied to candidates created for the isolated pilot. The preview adds
a route token tied to the exact exam, SWEEP attempt and provider student ID
when provisioning a candidate. Production checks the ParaLearn HMAC and that
token before passing the original body and signature to the configured preview.
The preview verifies the provider signature again against the original bytes.

- Configure `PARALEARN_PILOT_WEBHOOK_KEY` with the same dedicated random value
  in the production and preview secret stores. Set
  `PARALEARN_PILOT_WEBHOOK_EXAM_IDS` to the seven verified DCS exam IDs in both
  deployments. Both must have the workspace webhook signing secret.
- Set `PARALEARN_PILOT_WEBHOOK_LEARNERS` only in the isolated preview, using the
  exact synthetic Django usernames from the DCS pilot roster. Set
  `SWEEP_DCS_PILOT_PROJECT_REF` in the same environment to the isolated
  Supabase project reference. The receiver checks `DATABASE_URL` and
  `SUPABASE_URL` against that reference during startup. Set
  `PARALEARN_PILOT_WEBHOOK_URL` only in production, using the verified preview's
  HTTPS address and `/courses/paralearn/webhook/` path. If the Vercel preview
  requires an automation bypass, supply `PARALEARN_PILOT_VERCEL_BYPASS_SECRET`
  in the production secret store so the relay can send it in a request header.
- Verify the target is the isolated database deployment before the first pilot
  launch. The relay returns success only after the preview acknowledges the
  matching event. A delivery failure returns HTTP 503 to ParaLearn.
- To exercise replay during the hosted DCS pilot, set
  `PARALEARN_PILOT_REPLAY_EXAM_ID` in production to the verified DCS final exam
  ID. After staging acknowledges a genuinely signed pilot grade for the first
  time, the relay sends the exact same request again and requires a duplicate
  acknowledgement. The staging audit verifies the matching grade receipt's
  replay count. Remove the setting after recording the pilot evidence.

1. Apply the Django migrations in the pilot environment. Confirm row-level
   security and the absence of direct Data API role grants on the three
   school-final tables and the signed certificate artwork table.
2. Reconcile the published roster-only DCS final and six course CBT IDs against
   the private ParaLearn verification reports. Bind the six courses in an
   isolated pilot environment and preserve the existing legacy course mappings.
   Preview the release with `manage.py map_paralearn_assessments --preserve-existing --dry-run --from-json <verified mapping>`.
   For an authorised release, remove `--dry-run` and recheck the mappings.
3. Configure the normal ParaLearn server credentials and a DCS entry in
   `PARALEARN_SCHOOL_RELEASES` in pilot mode, with the verified exam ID and exact Django usernames.
   Keep public school enrolment and certificate issuance closed. Deploy the
   preview and verify its isolation, roster and course materials.
4. For the shared ParaLearn workspace, verify the registered production
   webhook runs a relay-capable build with the verified preview as its
   destination. If an earlier build is serving that route, release the relay
   before the first real pilot attempt. Keep production school releases and
   issuance closed. Confirm the existing course bindings and public school
   enrolment gates before accepting pilot traffic.
5. Grant the named examiner and moderator permission to view school final
   attempts. Grant the examiner `learning.attest_school_final_marks` and grant
   both the independent moderator and the appeal reviewer
   `learning.moderate_school_final`. Include both in the school's moderator
   list. In Django admin,
   open the attempt and select **School final review and certificate**. Match the
   ParaLearn attempt reference to the marking evidence. The examiner attests
   the marking, then the moderator approves it or returns it for a fresh
   attestation. Record the evidence reference with each decision and keep
   sensitive evidence in the authorised examiner system. For an appeal, assign
   a moderator who did not mark or approve the result under appeal.
6. As the synthetic learner, enrol from the DCS page, complete all six courses
   with verified CBT passes, launch the final, and submit it. Confirm receipt
   of the signed submission and graded events against one attempt. Verify the
   grade and that duplicate delivery is harmless before completing the staff
   review. Confirm eligibility for a moderated pass and ineligibility for an
   unmoderated or failing result. The pilot currently permits one school-final
   attempt per learner and provider exam.

Use three named synthetic pilot accounts for the pass, fail and unfinished
course cases. After exercising signed delivery replay and issuing the test
certificate, record the audit output:

```text
manage.py audit_school_final_pilot --school DCS --passing <pilot-pass> --failing <pilot-fail> --incomplete <pilot-incomplete> --provider --require-complete
```

The audit compares the signed submission and grade receipts with the SWEEP
attempt and the authenticated ParaLearn result slip. It checks moderation,
certificate issuance and evidence of a matching delivery being replayed.
It prints milestone checks without the learner usernames, provider IDs,
marks or exam content. Record mobile, certificate download and public
verification checks alongside the audit result.

Academic eligibility appears on the school page after an approved passing
result and six verified course completions. The pilot learner can appeal from
the same page. A separate moderator resolves the appeal. An open appeal or
conflicting signed grade suspends verification and downloads for that
certificate until the underlying result is eligible again.

### School certificate release

For the isolated pilot, keep `certificate_issuance_open` false while checking
the signed results and moderation decisions. After the synthetic passing
learner is eligible, enable issuance in staging with the approved signature
pair and named issuer. Issue the test certificate there, then verify its
download and public status on the preview. Keep production issuance closed
until the completed pilot and certificate artwork have been approved for
release.

Version the approved signatures as a pair and set the following on the server.
Store signature data through the deployment secret manager. Use compact PNGs
with the signature cropped, no unrelated marks, and no more than 1200 by 480
pixels per image.

```text
SWEEP_CERTIFICATE_SIGNATORY_VERSION=<approved version or release reference>
SWEEP_CERTIFICATE_HEAD_OF_LEARNING=<approved name>
SWEEP_CERTIFICATE_FOUNDER_SIGNATURE_PNG=<base64 of the approved Prof. Mina Ogbanga PNG>
SWEEP_CERTIFICATE_HEAD_SIGNATURE_PNG=<base64 of the approved Head of Learning PNG>
```

The issuer needs **Can view school final attempt** and **Can issue approved
school certificates**. In the attempt's **School final review and
certificate** page, select **Issue school certificate**. SWEEP checks the
signed grade, human decision and course completions again, records the
issuer and signatory version, and stores the exact PNG and PDF. The learner
can download both from **Badges & certificates**. The verification URL
printed on the certificate lets an external reader check its current status.
Signature changes apply to future issuance. Use the normal credential
revocation control if an issued certificate must be withdrawn.

### Releasing schools in batches

Set `PARALEARN_SCHOOL_RELEASES` to a JSON object keyed by school code. For example,
an isolated DCS pilot can use the following shape with the verified exam ID
and assigned accounts:

```json
{
  "DCS": {
    "exam_id": "exam_replace_with_verified_id",
    "mode": "pilot",
    "learners": ["synthetic_learner"],
    "examiners": ["assigned_examiner"],
    "moderators": ["assigned_moderator", "assigned_appeal_reviewer"],
    "issuers": ["assigned_issuer"],
    "certificate_issuance_open": false
  }
}
```

- Use `closed` for future releases, `pilot` for named learners, and `open` for
  learners already enrolled. Public enrolment also requires the school's
  **Enrolment open** switch and all course CBT bindings. New installations have
  no school release configuration.
- After the signed-result pilot passes, verify each proposed public batch while
  its schools are still closed. Pass the candidate release registry with
  `--proposed-config <registry.json>` and repeat `--school` for every school in
  the batch. Include `--provider --workspace <verified workspace ID>` for the
  authenticated exam checks. The command checks the proposal without writing
  the registry or changing enrolment. Existing releases outside the batch must
  match the current registry.
- Run `manage.py verify_school_assessment_release --school DCS --provider --workspace <verified workspace ID>`
  before the pilot and after each authorised rollout change. Repeat `--school`
  to verify a batch. The command checks the active approved curriculum, pass
  mark, mapped course exams, and the published roster-only final's 48 items
  and 100 total marks. It also checks assigned learner and staff accounts,
  review and issuance permissions, including at least two authorised moderators
  for independent appeals, and the approved signatory configuration when
  issuance is enabled. It performs read-only checks. Use the
  signed-result pilot to prove event delivery.
- The approved curriculum register contains course codes, pass marks and
  version labels. Each launch snapshots the required course IDs and pass
  mark so later catalogue changes cannot change an existing result.
- For a quick pause, set that school's release to `closed` and turn its public
  enrolment switch off. Retain its staff assignments while reviewing
  existing attempts. The signed result listener can still finish recording
  submissions already in progress.

The original DCS environment variables remain supported when the new registry
is unset. The school registry takes precedence as soon as it is configured.

An authorised DCS pilot can also restrict course assessments on the shared
deployment. Set `PARALEARN_DCS_COURSE_PILOT_ONLY=1` and verify access before
binding the six course exams. Only learners in a configured DCS `pilot`
release can launch or retry the six CBTs. Without that pilot roster, launches
stay closed for those courses. Public catalogue cards show the assessments as
pending. The ParaLearn preflight also checks roster-only access for each of
the six exams. The public school-release check fails while this setting is
enabled. Keep the restriction in place until the course assessments are
approved for public access.

Use dedicated synthetic accounts for a shared-deployment DCS pilot. Course
and school-final attempts retain their pilot designation, and school finals
using pilot course passes produce pilot certificates. The resulting badges
and certificates show a test label and are verifiable only by their signed-in
holder. Apply the pilot credential migrations before deploying the pilot
build. The database defaults keep assessment and credential writes from
the existing build valid during deployment. Verify the pilot build before
enabling the course restriction. Use the normal approved issuance process
for the test case.

For the shared-deployment replay check, set `PARALEARN_PILOT_REPLAY_EXAM_ID`
to the verified DCS final ID. On the first authenticated grade for a DCS
test attempt, SWEEP passes the same bytes through its result handler again
and verifies that the handler recognises a duplicate. The first grade and
the replay check are recorded together. This exercises replay inside SWEEP
after a real ParaLearn delivery. Remove the setting once the evidence is
recorded.
