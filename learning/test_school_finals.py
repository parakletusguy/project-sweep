import hashlib
import hmac
from base64 import b64encode
from io import BytesIO, StringIO
import json
from datetime import timedelta
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
import uuid

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Permission
from django.core.management import call_command, CommandError
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone
from PIL import Image
from pypdf import PdfReader

from courses.models import Course
from credentials.models import Badge, Certificate, SchoolCertificateIssuance
from credentials.school_certificates import issue_school_certificate
from credentials.services import revoke_credential
from schools.models import School
from .models import CourseAssessmentAttempt, CourseProgress, SchoolFinalAttempt, SchoolFinalEvent, SchoolFinalReview
from .paralearn import LaunchResponse
from .school_finals import certificate_eligible
from .school_releases import approved_curricula


@override_settings(
    PARALEARN_DCS_PILOT_EXAM_ID="exam_dcs_test",
    PARALEARN_DCS_PILOT_LEARNERS={"pilot-learner"},
    PARALEARN_API_BASE_URL="https://cbt.pln.ng/api/cbt",
    PARALEARN_API_KEY="test-workspace-key",
    PARALEARN_WEBHOOK_SIGNING_SECRET="test-school-secret",
)
class SchoolFinalPilotTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        users = get_user_model().objects
        cls.learner = users.create_user(username="pilot-learner")
        cls.outsider = users.create_user(username="other-learner")
        cls.marker = users.create_user(username="marker", is_staff=True)
        cls.moderator = users.create_user(username="moderator", is_staff=True)
        cls.appeal_reviewer = users.create_user(username="appeal-reviewer", is_staff=True)
        school_perms = {
            permission.codename: permission for permission in Permission.objects.filter(
                content_type__app_label="learning", content_type__model="schoolfinalattempt"
            )
        }
        for staff in (cls.marker, cls.moderator, cls.appeal_reviewer):
            staff.user_permissions.add(school_perms["view_schoolfinalattempt"],
                                       school_perms["moderate_school_final"])
        cls.marker.user_permissions.add(school_perms["attest_school_final_marks"])
        cls.school = School.objects.create(
            name="Disasters and Conflict", code="DCS", enrollment_open=False, target_course_count=6,
        )
        cls.courses = [
            Course.objects.create(school=cls.school, course_code=f"SWP-{n}", title=f"Pilot course {n}")
            for n in range(179, 185)
        ]

    def setUp(self):
        self.client.force_login(self.learner)
        self.launch_url = reverse("school_exam", args=[self.school.slug])
        self.enroll_url = reverse("enroll_in_school", args=[self.school.slug])
        self.timestamp = timezone.now()
        self.submitted = (self.timestamp - timedelta(minutes=10)).isoformat()

    def enroll(self):
        self.client.post(self.enroll_url)
        return self.learner.school_enrollments.get(school=self.school)

    def verify_courses(self, courses=None):
        for course in self.courses if courses is None else courses:
            CourseProgress.objects.filter(user=self.learner, course=course).update(
                status=CourseProgress.Status.COMPLETED
            )
            CourseAssessmentAttempt.objects.create(
                user=self.learner, course=course, status=CourseAssessmentAttempt.Status.PASSED,
                passed=True, score=80, result_verified_at=self.timestamp,
            )

    def launch(self):
        candidate = LaunchResponse("cand_test_1", "https://cbt.pln.ng/take/pilot")
        with patch("learning.school_finals.ParaLearnClient.provision_candidate", return_value=candidate) as provision:
            first = self.client.post(self.launch_url)
            second = self.client.post(self.launch_url)
        self.assertRedirects(first, candidate.launch_url, fetch_redirect_response=False)
        self.assertEqual(second.url, first.url)
        self.assertEqual(provision.call_args_list[0].kwargs, provision.call_args_list[1].kwargs)
        return self.learner.school_enrollments.get(school=self.school).final_attempts.get()

    def event(self, attempt, *, kind="exam.attempt.graded", event_id="evt_grade", **fields):
        return {
            "event": kind, "eventId": event_id, "timestamp": self.timestamp.isoformat(),
            "examId": attempt.provider_exam_id, "examCode": attempt.exam_code,
            "attemptId": "att_test_1", "externalAttemptId": str(attempt.id),
            "studentId": str(attempt.provider_student_id), "status": "SUBMITTED",
            "totalMarks": 100, "score": 76.5, "percentage": 76.5,
            "submittedAt": self.submitted, "candidatePin": "example-only", **fields,
        }

    def deliver(self, payload, *, signature_key=b"test-school-secret"):
        body = json.dumps(payload).encode()
        signature = hmac.new(signature_key, body, hashlib.sha256).hexdigest()
        return self.client.post(
            reverse("paralearn_result_webhook"), body, content_type="application/json",
            HTTP_X_CBT_EVENT=payload["event"], HTTP_X_CBT_EVENT_ID=payload["eventId"],
            HTTP_X_CBT_TIMESTAMP=payload["timestamp"], HTTP_X_CBT_SIGNATURE="sha256=" + signature,
        )

    def staff_review(self, staff, attempt, kind):
        self.client.force_login(staff)
        url = reverse("admin:learning_schoolfinalattempt_review", args=[attempt.id])
        return self.client.post(url, {"kind": kind, "reason": "Recorded against the test rubric."})

    def test_closed_school_allows_only_named_pilot_and_verified_course_completion(self):
        self.client.force_login(self.outsider)
        self.client.post(self.enroll_url)
        self.assertFalse(self.outsider.school_enrollments.exists())
        self.client.force_login(self.learner)
        self.enroll()
        self.verify_courses(self.courses[:-1])
        CourseProgress.objects.filter(user=self.learner, course=self.courses[-1]).update(
            status=CourseProgress.Status.COMPLETED
        )
        with patch("learning.school_finals.ParaLearnClient.provision_candidate") as provision:
            self.client.post(self.launch_url)
            provision.assert_not_called()
        self.assertFalse(SchoolFinalAttempt.objects.exists())
        self.school.refresh_from_db()
        self.assertFalse(self.school.enrollment_open)

    def test_signed_submission_then_grade_requires_independent_moderation(self):
        self.enroll()
        self.verify_courses()
        attempt = self.launch()
        review_url = reverse("admin:learning_schoolfinalattempt_review", args=[attempt.id])
        submitted = self.event(attempt, kind="exam.attempt.completed", event_id="evt_submitted", score=40, percentage=40)
        self.assertEqual(self.deliver(submitted).status_code, 200)
        attempt.refresh_from_db()
        self.assertIsNotNone(attempt.submitted_at)
        self.assertIsNone(attempt.score)
        self.client.force_login(self.marker)
        waiting = self.client.get(review_url)
        self.assertContains(waiting, "Awaiting the signed result from ParaLearn.")
        self.assertNotContains(waiting, "Record decision")
        grade = self.event(attempt)
        self.assertEqual(self.deliver(grade, signature_key=b"incorrect").status_code, 401)
        self.assertEqual(self.deliver(dict(grade, studentId=str(uuid.uuid4()))).status_code, 422)
        self.assertEqual(self.deliver(dict(grade, examId="other-exam")).status_code, 422)
        self.assertEqual(self.deliver(dict(grade, totalMarks=60)).status_code, 422)
        self.assertEqual(self.deliver(grade).status_code, 200)
        self.assertTrue(self.deliver(grade).json()["duplicate"])
        self.assertEqual(self.deliver(dict(grade, score=79, percentage=79)).status_code, 422)
        self.assertEqual(SchoolFinalEvent.objects.count(), 2)
        self.assertEqual(SchoolFinalEvent.objects.get(event_id="evt_grade").replay_count, 1)
        attempt.refresh_from_db()
        self.assertFalse(certificate_eligible(attempt))
        early_moderation = self.staff_review(self.moderator, attempt, "approved")
        self.assertContains(early_moderation, "This decision is unavailable in the current review state.")
        self.assertNotContains(early_moderation, "Record decision")
        self.assertFalse(SchoolFinalReview.objects.exists())
        self.client.force_login(self.marker)
        marking = self.client.get(review_url)
        self.assertContains(marking, "Awaiting examiner attestation.")
        self.assertContains(marking, '<option value="marked">Marking attested</option>', html=True)
        self.assertNotContains(marking, 'value="approved"')
        self.assertEqual(self.staff_review(self.marker, attempt, "marked").status_code, 302)
        self.assertNotContains(self.client.get(review_url), "Record decision")
        self.assertEqual(self.staff_review(self.marker, attempt, "approved").status_code, 403)
        self.client.force_login(self.moderator)
        moderation = self.client.get(review_url)
        self.assertContains(moderation, '<option value="approved">Moderation approved</option>', html=True)
        self.assertContains(moderation, '<option value="returned">Moderation returned</option>', html=True)
        self.assertNotContains(moderation, 'value="upheld"')
        self.assertEqual(self.staff_review(self.moderator, attempt, "approved").status_code, 302)
        self.assertTrue(certificate_eligible(attempt))
        self.client.force_login(self.learner)
        self.assertContains(self.client.get(self.school.get_absolute_url()), "Final score")
        self.assertFalse(Certificate.objects.exists())
        self.assertFalse(Badge.objects.exists())

    def test_grade_can_arrive_first_and_conflicting_grade_clears_eligibility(self):
        self.enroll()
        self.verify_courses()
        attempt = self.launch()
        self.assertEqual(self.deliver(self.event(attempt)).status_code, 200)
        self.assertEqual(self.deliver(self.event(
            attempt, kind="exam.attempt.completed", event_id="evt_late_submission", score=31, percentage=31,
        )).status_code, 200)
        self.staff_review(self.marker, attempt, "marked")
        self.staff_review(self.moderator, attempt, "approved")
        attempt.refresh_from_db()
        self.assertTrue(certificate_eligible(attempt))
        conflict = self.event(attempt, event_id="evt_grade_2", score=68, percentage=68)
        self.assertEqual(self.deliver(conflict).status_code, 200)
        attempt.refresh_from_db()
        self.assertTrue(attempt.result_disputed)
        self.assertFalse(certificate_eligible(attempt))
        url = reverse("admin:learning_schoolfinalattempt_review", args=[attempt.pk])
        self.client.force_login(self.appeal_reviewer)
        self.assertContains(self.client.get(url), "Ask ParaLearn to send a new signed result")
        self.assertContains(self.client.post(url, {"event_id": "evt_grade_2", "reason": "Ambiguous grade"}),
                            "latest unambiguous signed grade")
        later = (self.timestamp + timedelta(minutes=1)).isoformat()
        corrected = self.event(attempt, event_id="evt_grade_3", score=75, percentage=75, timestamp=later)
        self.assertEqual(self.deliver(corrected).status_code, 200)
        self.assertTrue(self.deliver(corrected).json()["duplicate"])
        self.client.force_login(self.marker)
        self.assertEqual(self.client.post(url, {"event_id": "evt_grade_3", "reason": "Examiner attempts review"}).status_code, 403)
        self.client.force_login(self.appeal_reviewer)
        self.assertContains(self.client.get(url), "Latest signed grade 75.00")
        self.assertEqual(self.client.post(url, {"event_id": "evt_grade_3", "reason": "Matched signed ParaLearn revision"}).status_code, 302)
        attempt.refresh_from_db()
        decision = attempt.reviews.last()
        self.assertEqual(decision.kind, SchoolFinalReview.Kind.CORRECTED)
        self.assertEqual(decision.source_event.event_id, "evt_grade_3")
        self.assertFalse(attempt.result_disputed)
        self.assertFalse(certificate_eligible(attempt))
        self.assertEqual(self.staff_review(self.marker, attempt, "marked").status_code, 302)
        self.assertEqual(self.staff_review(self.moderator, attempt, "approved").status_code, 302)
        self.assertTrue(certificate_eligible(attempt))
        old = self.event(attempt, event_id="evt_grade_4", score=68, percentage=68)
        self.assertEqual(self.deliver(old).status_code, 200)
        attempt.refresh_from_db()
        self.assertTrue(certificate_eligible(attempt))

    @override_settings(
        PARALEARN_PILOT_WEBHOOK_URL="",
        PARALEARN_PILOT_WEBHOOK_KEY="test-routing-key",
        PARALEARN_PILOT_WEBHOOK_EXAM_IDS={"exam_dcs_test"},
        PARALEARN_PILOT_WEBHOOK_LEARNERS={"pilot-learner"},
    )
    def test_shared_webhook_forwards_only_the_original_signed_pilot_envelope(self):
        self.enroll()
        self.verify_courses()
        launch_url = "https://pln.ng/take/pilot"
        with patch("learning.paralearn.ParaLearnClient._request_json", return_value={
            "id": "candidate-isolated-pilot", "launchUrl": launch_url,
        }) as provision:
            self.assertRedirects(self.client.post(self.launch_url), launch_url, fetch_redirect_response=False)
        _, _, candidate = provision.call_args.args
        self.assertIn("sweepPilotRoute", candidate["metadata"])
        attempt = self.learner.school_enrollments.get(school=self.school).final_attempts.get()
        submitted = self.event(attempt, kind="exam.attempt.completed", event_id="evt_relay_submission",
                               metadata=candidate["metadata"])
        grade = self.event(attempt, event_id="evt_relay_grade", metadata=candidate["metadata"])
        reported = []
        staging_url = "https://sweep-isolated-demo.vercel.app/courses/paralearn/webhook/"

        with self.settings(PARALEARN_PILOT_WEBHOOK_URL=staging_url), patch(
            "learning.paralearn.urlopen", side_effect=TimeoutError,
        ):
            self.assertEqual(self.deliver(submitted).status_code, 503)
        self.assertFalse(attempt.events.exists())

        def stage_without_duplicate_check(request, *, timeout):
            response = BytesIO(json.dumps({
                "event_id": grade["eventId"], "result_applied": True, "duplicate": False,
            }).encode())
            response.status = 200
            return response

        with self.settings(
            PARALEARN_PILOT_WEBHOOK_URL=staging_url, PARALEARN_PILOT_REPLAY_EXAM_ID="exam_dcs_test",
        ), patch("learning.paralearn.urlopen", side_effect=stage_without_duplicate_check) as relay:
            self.assertEqual(self.deliver(grade).status_code, 503)
            self.assertEqual(relay.call_count, 2)

        def stage_delivery(request, *, timeout):
            self.assertEqual(timeout, 5)
            self.assertEqual(request.get_full_url(), staging_url)
            headers = dict((key.lower(), value) for key, value in request.header_items())
            self.assertEqual(headers["x-vercel-protection-bypass"], "preview-test-secret")
            payload = submitted if headers["x-cbt-event-id"] == submitted["eventId"] else grade
            self.assertEqual(request.data, json.dumps(payload).encode())
            with self.settings(PARALEARN_PILOT_WEBHOOK_URL=""):
                received = self.client.post(
                    reverse("paralearn_result_webhook"), request.data, content_type="application/json",
                    headers={key: value for key, value in headers.items() if key.startswith("x-cbt-")},
                )
            reported.append(received.json())
            response = BytesIO(received.content)
            response.status = received.status_code
            return response

        with self.settings(
            PARALEARN_PILOT_WEBHOOK_URL=staging_url,
            PARALEARN_PILOT_VERCEL_BYPASS_SECRET="preview-test-secret",
            PARALEARN_PILOT_REPLAY_EXAM_ID="exam_dcs_test",
        ), patch("learning.paralearn.urlopen", side_effect=stage_delivery) as relay:
            self.assertEqual(self.deliver(submitted, signature_key=b"incorrect").status_code, 401)
            self.assertEqual(self.deliver(dict(submitted, studentId=str(uuid.uuid4()))).status_code, 422)
            relay.assert_not_called()
            self.assertTrue(self.deliver(submitted).json()["pilot_forwarded"])
            self.assertEqual(relay.call_count, 1)
            self.assertTrue(self.deliver(grade).json()["pilot_forwarded"])
            self.assertEqual(relay.call_count, 3)
            self.assertTrue(self.deliver(grade).json()["pilot_forwarded"])
            self.assertEqual(relay.call_count, 4)
        self.assertEqual([reply["duplicate"] for reply in reported], [False, False, True, True])
        self.assertEqual(attempt.events.count(), 2)
        self.assertEqual(attempt.events.get(event_id="evt_relay_grade").replay_count, 2)

    def test_different_moderator_resolves_appeal_and_a_fail_stays_ineligible(self):
        self.enroll()
        self.verify_courses()
        attempt = self.launch()
        self.assertEqual(self.deliver(self.event(attempt, score=69.99, percentage=69.99)).status_code, 200)
        self.staff_review(self.marker, attempt, "marked")
        self.staff_review(self.moderator, attempt, "approved")
        self.assertEqual(self.staff_review(self.moderator, attempt, "appeal").status_code, 302)
        url = reverse("admin:learning_schoolfinalattempt_review", args=[attempt.id])
        self.assertNotContains(self.client.get(url), "Record decision")
        self.assertEqual(self.staff_review(self.moderator, attempt, "upheld").status_code, 403)
        self.client.force_login(self.appeal_reviewer)
        self.assertContains(self.client.get(url), '<option value="upheld">Result upheld</option>', html=True)
        self.assertEqual(self.staff_review(self.appeal_reviewer, attempt, "upheld").status_code, 302)
        attempt.refresh_from_db()
        self.assertFalse(certificate_eligible(attempt))

    def test_admin_cannot_issue_a_coded_school_certificate_manually(self):
        admin = get_user_model().objects.create_superuser(username="credential-admin", password="unused")
        self.client.force_login(admin)
        response = self.client.post(reverse("admin:credentials_certificate_add"), {
            "user": self.learner.pk, "school": self.school.pk, "status": "active",
        })
        self.assertContains(response, "Coded-school certificates require the approved issuance workflow.")
        self.assertFalse(Certificate.objects.exists())

    @staticmethod
    def sample_signature(color):
        buffer = BytesIO()
        Image.new("RGB", (20, 12), color).save(buffer, format="PNG")
        return b64encode(buffer.getvalue()).decode("ascii")

    def test_issuance_needs_approved_signatories_and_remains_linked_to_appeal_state(self):
        self.enroll()
        self.verify_courses()
        attempt = self.launch()
        self.deliver(self.event(attempt))
        self.staff_review(self.marker, attempt, "marked")
        self.staff_review(self.moderator, attempt, "approved")
        issuer = get_user_model().objects.create_user(username="pilot-issuer", is_staff=True)
        issuer.user_permissions.add(*Permission.objects.filter(
            content_type__app_label__in=("learning", "credentials"),
            codename__in=("view_schoolfinalattempt", "issue_school_certificate"),
        ))
        issue_url = reverse("admin:learning_schoolfinalattempt_issue", args=[attempt.id])
        self.assertEqual(self.client.post(issue_url).status_code, 403)
        self.client.force_login(issuer)
        self.assertEqual(self.client.get(issue_url).status_code, 405)
        response = self.client.post(issue_url, follow=True)
        self.assertContains(response, "Certificate issuance is closed for this attempt.")
        with self.settings(SWEEP_DCS_CERTIFICATE_ISSUANCE_OPEN=True):
            response = self.client.post(issue_url, follow=True)
            self.assertContains(response, "Head of Learning name are required")
            self.assertFalse(Certificate.objects.exists())
            with self.settings(
                SWEEP_CERTIFICATE_SIGNATORY_VERSION="pilot-test-only",
                SWEEP_CERTIFICATE_HEAD_OF_LEARNING="Sample Head of Learning",
                SWEEP_CERTIFICATE_FOUNDER_SIGNATURE_PNG=self.sample_signature("navy"),
                SWEEP_CERTIFICATE_HEAD_SIGNATURE_PNG=self.sample_signature("green"),
            ):
                response = self.client.post(issue_url, follow=True)
                self.assertContains(response, "School certificate issued.")
                self.assertContains(self.client.post(issue_url, follow=True), "School certificate already issued.")
        artifact = SchoolCertificateIssuance.objects.get()
        self.assertEqual(artifact.attempt_id, attempt.id)
        self.assertEqual(artifact.issued_by_id, issuer.id)
        self.assertEqual(artifact.approved_review.actor_id, self.moderator.id)
        self.assertEqual(artifact.signatory_version, "pilot-test-only")
        certificate = Certificate.objects.get()
        pdf_url = reverse("certificate_pdf", args=[certificate.uid])
        png_url = reverse("certificate_png", args=[certificate.uid])
        verification_url = reverse("verify_credential", args=[certificate.uid])
        public = self.client.get(verification_url)
        self.assertContains(public, "Credential verified")
        self.assertContains(public, "Prof. Mina Ogbanga")
        self.assertContains(public, "Sample Head of Learning")
        self.assertEqual(self.client.get(png_url).status_code, 404)
        appeal_url = reverse("school_final_appeal", args=[attempt.id])
        self.assertEqual(self.client.post(appeal_url, {"reason": "Wrong learner"}).status_code, 404)
        self.client.force_login(self.learner)
        self.assertEqual(self.client.get(png_url).content, bytes(artifact.png_bytes))
        pdf = self.client.get(pdf_url).content
        self.assertEqual(pdf, bytes(artifact.pdf_bytes))
        self.assertEqual(len(PdfReader(BytesIO(pdf)).pages), 1)
        school_url = self.school.get_absolute_url()
        credentials_url = reverse("my_credentials")
        school_page = self.client.get(school_url)
        self.assertContains(school_page, "Appeal the school final result")
        self.assertContains(school_page, verification_url)
        self.assertEqual(self.client.post(appeal_url, {"reason": "Review my written section."}).status_code, 302)
        held_public = self.client.get(verification_url)
        self.assertContains(held_public, "Credential under review")
        self.assertNotContains(held_public, certificate.issued_to_name)
        for url in (school_url, credentials_url):
            held = self.client.get(url)
            self.assertContains(held, "Certificate under review")
            self.assertNotContains(held, pdf_url)
        self.assertEqual(self.client.get(pdf_url).status_code, 404)
        self.assertEqual(self.staff_review(self.moderator, attempt, "upheld").status_code, 403)
        self.assertEqual(self.staff_review(self.appeal_reviewer, attempt, "upheld").status_code, 302)
        self.client.force_login(self.learner)
        self.assertEqual(self.client.get(pdf_url).content, pdf)
        self.assertContains(self.client.get(verification_url), "Credential verified")
        self.assertContains(self.client.get(credentials_url), pdf_url)
        revoke_credential(certificate, reason="Synthetic pilot lifecycle check")
        self.assertEqual(self.client.get(pdf_url).status_code, 404)
        self.assertContains(self.client.get(verification_url), "This credential was revoked")
        for url in (school_url, credentials_url):
            revoked = self.client.get(url)
            self.assertContains(revoked, "Certificate revoked")
            self.assertNotContains(revoked, "Certificate issuance is pending")
            self.assertNotContains(revoked, pdf_url)

    def test_direct_replay_check_uses_only_an_authenticated_pilot_grade(self):
        self.enroll()
        self.verify_courses()
        with self.settings(PARALEARN_DCS_COURSE_PILOT_ONLY=True, PARALEARN_PILOT_WEBHOOK_URL="",
                           PARALEARN_PILOT_REPLAY_EXAM_ID="exam_dcs_test"):
            attempt = self.launch()
            self.assertTrue(attempt.is_pilot_test)
            submitted = self.event(attempt, kind="exam.attempt.completed", event_id="direct-submit")
            grade = self.event(attempt, event_id="direct-grade")
            self.assertEqual(self.deliver(grade, signature_key=b"unauthenticated").status_code, 401)
            self.assertFalse(attempt.events.exists())
            self.assertTrue(self.deliver(submitted).json()["result_applied"])
            self.assertEqual(attempt.events.get(event_id="direct-submit").replay_count, 0)
            with self.settings(PARALEARN_PILOT_REPLAY_EXAM_ID="exam_other"):
                self.assertTrue(self.deliver(self.event(attempt, event_id="outside-replay-check")).json()["result_applied"])
            self.assertEqual(attempt.events.get(event_id="outside-replay-check").replay_count, 0)
            self.assertEqual(self.deliver(grade).json(), {
                "event_id": "direct-grade", "duplicate": False, "result_applied": True,
            })
            self.assertEqual(attempt.events.get(event_id="direct-grade").replay_count, 1)
            self.assertTrue(self.deliver(grade).json()["duplicate"])
            self.assertEqual(attempt.events.get(event_id="direct-grade").replay_count, 2)
            self.assertFalse(attempt.reviews.exists())

    def test_school_certificate_from_pilot_course_passes_stays_private(self):
        self.enroll()
        self.verify_courses()
        CourseAssessmentAttempt.objects.filter(user=self.learner).update(is_pilot_test=True)
        # A later release configuration must not make these verified pilot results public.
        attempt = self.launch()
        self.assertTrue(attempt.is_pilot_test)
        self.assertEqual(self.deliver(self.event(attempt)).status_code, 200)
        self.staff_review(self.marker, attempt, "marked")
        self.staff_review(self.moderator, attempt, "approved")
        issuer = get_user_model().objects.create_user(username="test-credential-issuer", is_staff=True)
        issuer.user_permissions.add(Permission.objects.get(
            content_type__app_label="credentials", codename="issue_school_certificate",
        ))
        with self.settings(
            SWEEP_DCS_CERTIFICATE_ISSUANCE_OPEN=True,
            SWEEP_CERTIFICATE_SIGNATORY_VERSION="local-pilot-test",
            SWEEP_CERTIFICATE_HEAD_OF_LEARNING="Sample Head of Learning",
            SWEEP_CERTIFICATE_FOUNDER_SIGNATURE_PNG=self.sample_signature("navy"),
            SWEEP_CERTIFICATE_HEAD_SIGNATURE_PNG=self.sample_signature("green"),
        ):
            certificate, created = issue_school_certificate(attempt_id=attempt.id, actor=issuer)
        self.assertTrue(created)
        self.assertTrue(certificate.is_pilot_test)
        verification_url = reverse("verify_credential", args=[certificate.uid])
        self.client.logout()
        self.assertEqual(self.client.get(verification_url).status_code, 404)
        self.client.force_login(self.outsider)
        self.assertEqual(self.client.get(verification_url).status_code, 404)
        self.assertEqual(self.client.get(reverse("certificate_pdf", args=[certificate.uid])).status_code, 404)
        self.client.force_login(self.learner)
        self.assertContains(self.client.get(verification_url), "Pilot test credential verified")
        self.assertEqual(self.client.get(reverse("certificate_pdf", args=[certificate.uid])).status_code, 200)

    def test_second_school_full_launch_is_gated_and_uses_its_snapshot(self):
        school = School.objects.create(name="Vocational and Technical Skills", code="VTS", enrollment_open=True)
        curriculum = approved_curricula()["VTS"]
        course_rows = [
            Course.objects.create(school=school, course_code=code, title=f"Vocational course {code}",
                                  paralearn_assessment_id=f"exam_{code}")
            for code in sorted(curriculum.course_codes)
        ]
        enrollment_url = reverse("enroll_in_school", args=[school.slug])
        launch_url = reverse("school_exam", args=[school.slug])
        config = {"VTS": {"exam_id": "exam_vts_test", "mode": "open",
                          "examiners": [self.marker.username], "moderators": [self.moderator.username]}}
        self.client.post(enrollment_url)
        self.assertFalse(self.learner.school_enrollments.filter(school=school).exists())
        with self.settings(PARALEARN_SCHOOL_RELEASES=json.dumps(config)):
            self.client.post(enrollment_url)
            self.verify_courses(course_rows)
            with patch("learning.school_finals.ParaLearnClient.provision_candidate", return_value=LaunchResponse(
                "cand_vts", "https://cbt.pln.ng/take/vts",
            )) as provision:
                self.assertEqual(self.client.post(launch_url).url, "https://cbt.pln.ng/take/vts")
            self.assertEqual(provision.call_args.kwargs["exam_id"], "exam_vts_test")
            attempt = SchoolFinalAttempt.objects.get(enrollment__school=school)
            self.assertEqual(attempt.exam_code, "SWEEP-VTS-FINAL")
            self.assertEqual(set(attempt.required_course_ids), {course.pk for course in course_rows})
            self.assertEqual(self.deliver(self.event(attempt)).status_code, 200)
            self.assertEqual(self.staff_review(self.marker, attempt, "marked").status_code, 302)
            self.assertEqual(self.staff_review(self.appeal_reviewer, attempt, "approved").status_code, 404)
            self.assertEqual(self.staff_review(self.moderator, attempt, "approved").status_code, 302)
            attempt.refresh_from_db()
            self.assertTrue(certificate_eligible(attempt))
        with self.settings(PARALEARN_SCHOOL_RELEASES="invalid"):
            self.client.force_login(self.outsider)
            self.client.post(enrollment_url)
            self.assertFalse(self.outsider.school_enrollments.filter(school=school).exists())
            self.assertTrue(certificate_eligible(attempt))

    def test_release_verifier_checks_live_structure_and_course_bindings(self):
        for course in self.courses:
            Course.objects.filter(pk=course.pk).update(paralearn_assessment_id=f"exam_{course.course_code}")
        final = {
            "id": "exam_dcs_test", "workspaceId": "ws_test", "accessCode": "SWEEP-DCS-FINAL",
            "isPublished": True, "accessType": "ROSTER_ONLY", "showResultAfter": False, "totalMarks": 100,
            "questions": [{"question": {"type": kind, "marks": marks}} for kind, marks, count in
                          (("MCQ", 1, 40), ("SHORT_ESSAY", 5, 6), ("LONG_ESSAY", 15, 2)) for _ in range(count)],
        }
        exams = {f"exam_{course.course_code}": {
            "id": f"exam_{course.course_code}", "workspaceId": "ws_test",
            "accessCode": course.course_code, "accessType": "ROSTER_ONLY", "isPublished": True, "questions": [{}],
        } for course in self.courses}
        exams[final["id"]] = final
        with patch("learning.paralearn.ParaLearnClient.fetch_exam", side_effect=exams.__getitem__) as fetch:
            call_command("verify_school_assessment_release", school=["DCS"], provider=True, workspace="ws_test",
                         stdout=StringIO(), stderr=StringIO())
            self.assertEqual(fetch.call_count, 7)
            fetch.reset_mock()
            with TemporaryDirectory() as folder:
                path = Path(folder) / "proposed.json"
                path.write_text(json.dumps({
                    "DCS": {"exam_id": "exam_dcs_test", "mode": "open",
                            "examiners": [self.marker.username],
                            "moderators": [self.moderator.username, self.appeal_reviewer.username]},
                    "VTS": {"exam_id": "exam_vts_test", "mode": "closed"},
                }), encoding="utf-8")
                output = StringIO()
                call_command("verify_school_assessment_release", school=["DCS"], proposed_config=path,
                             provider=True, workspace="ws_test", stdout=output)
                self.assertIn("proposed open, 6 courses", output.getvalue())
                self.assertEqual(fetch.call_count, 7)
                errors = StringIO()
                with self.settings(PARALEARN_DCS_COURSE_PILOT_ONLY=True):
                    with self.assertRaisesMessage(CommandError, "failed validation"):
                        call_command("verify_school_assessment_release", school=["DCS"], proposed_config=path,
                                     stdout=StringIO(), stderr=errors)
                self.assertIn("still restricted to the pilot roster", errors.getvalue())
                self.school.refresh_from_db()
                self.assertFalse(self.school.enrollment_open)
                self.assertFalse(self.school.accepts_enrollment)

                self.school.enrollment_open = True
                self.school.save(update_fields=["enrollment_open"])
                errors = StringIO()
                with self.assertRaisesMessage(CommandError, "failed validation"):
                    call_command("verify_school_assessment_release", school=["DCS"], proposed_config=path,
                                 stdout=StringIO(), stderr=errors)
                self.assertIn("public enrolment to still be closed", errors.getvalue())
                self.school.enrollment_open = False
                self.school.save(update_fields=["enrollment_open"])
            course = exams[f"exam_{self.courses[0].course_code}"]
            course["accessType"] = "ACCESS_CODE"
            errors = StringIO()
            with self.assertRaisesMessage(CommandError, "failed validation"):
                call_command("verify_school_assessment_release", school=["DCS"], provider=True,
                             stdout=StringIO(), stderr=errors)
            self.assertIn("DCS pilot course CBTs require roster-only access", errors.getvalue())
            course["accessType"] = "ROSTER_ONLY"
            final["accessType"] = "ACCESS_CODE"
            with self.assertRaisesMessage(CommandError, "failed validation"):
                call_command("verify_school_assessment_release", school=["DCS"], provider=True,
                             stdout=StringIO(), stderr=StringIO())

    def test_proposed_batch_rejects_changes_to_unselected_schools(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "proposed.json"
            path.write_text(json.dumps({
                code: {"exam_id": exam, "mode": "open", "examiners": [self.marker.username],
                       "moderators": [self.moderator.username]}
                for code, exam in (("DCS", "exam_dcs_test"), ("VTS", "exam_vts_test"))
            }), encoding="utf-8")
            with self.assertRaisesMessage(CommandError, "Select each school"):
                call_command("verify_school_assessment_release", proposed_config=path)
            with patch("learning.paralearn.ParaLearnClient.fetch_exam") as fetch:
                with self.assertRaisesMessage(CommandError, "changes an unselected release for VTS"):
                    call_command("verify_school_assessment_release", school=["DCS"], proposed_config=path, provider=True)
            fetch.assert_not_called()

    def test_pilot_evidence_requires_three_names_and_keeps_personal_data_out(self):
        other = get_user_model().objects.create_user(username="incomplete-case")
        with self.settings(PARALEARN_DCS_PILOT_LEARNERS={
            self.learner.username, self.outsider.username, other.username,
        }):
            self.enroll()
            self.verify_courses()
            attempt = self.launch()
            submission = self.event(attempt, kind="exam.attempt.completed", event_id="evt_submission")
            self.deliver(submission)
            self.deliver(submission)
            grade = self.event(attempt)
            self.deliver(grade)
            self.staff_review(self.marker, attempt, "marked")
            self.staff_review(self.moderator, attempt, "approved")
            args = {"passing": self.learner.username, "failing": self.outsider.username, "incomplete": other.username}
            output = StringIO()
            with patch("learning.paralearn.ParaLearnClient.fetch_result", return_value=dict(grade, isPassed=True)):
                call_command("audit_school_final_pilot", **args, provider=True, stdout=output)
                self.assertFalse(json.loads(output.getvalue())["checks"]["passing"]["signed_delivery_replayed"])
                self.deliver(grade)
                output = StringIO()
                call_command("audit_school_final_pilot", **args, provider=True, stdout=output)
            evidence = json.loads(output.getvalue())
            passing = evidence["checks"]["passing"]
            self.assertTrue(passing["signed_delivery_replayed"])
            self.assertTrue(passing["authenticated_paralearn_grade_matches"])
            self.assertTrue(passing["expected_academic_outcome"])
            self.assertFalse(passing["certificate_matches_expected_outcome"])
            self.assertFalse(evidence["evidence_complete"])
            for private_value in (*args.values(), grade["studentId"], grade["attemptId"], str(attempt.id)):
                self.assertNotIn(private_value, output.getvalue())
            with self.assertRaisesMessage(CommandError, "checks are incomplete"):
                call_command("audit_school_final_pilot", **args, require_complete=True, stdout=StringIO())
            args["incomplete"] = args["passing"]
            with self.assertRaisesMessage(CommandError, "three distinct usernames"):
                call_command("audit_school_final_pilot", **args, stdout=StringIO())

    def test_release_verifier_validates_real_account_assignments_and_signatories(self):
        for course in self.courses:
            Course.objects.filter(pk=course.pk).update(paralearn_assessment_id=f"exam_{course.course_code}")
        entry = {
            "exam_id": "exam_dcs_test", "mode": "pilot", "learners": [self.learner.username],
            "examiners": [self.marker.username],
            "moderators": [self.moderator.username, self.appeal_reviewer.username],
        }

        def verify(**updates):
            registry = json.dumps({"DCS": {**entry, **updates}})
            output, errors = StringIO(), StringIO()
            with self.settings(PARALEARN_SCHOOL_RELEASES=registry):
                try:
                    call_command("verify_school_assessment_release", school=["DCS"], stdout=output, stderr=errors)
                except CommandError as exc:
                    return f"{exc} {errors.getvalue()}"
            return output.getvalue()

        self.assertIn("LMS checks passed", verify())
        self.assertIn("Assign a second moderator", verify(moderators=[self.moderator.username]))
        self.assertIn("moderators lacks an active staff account", verify(
            moderators=[self.moderator.username, self.outsider.username],
        ))
        self.assertIn("learner is missing or inactive", verify(learners=["missing-user"]))
        self.assertIn("examiners lacks an active staff account", verify(examiners=[self.outsider.username]))
        self.assertIn("issuers lacks an active staff account", verify(
            issuers=[self.marker.username], certificate_issuance_open=True,
        ))
        self.marker.user_permissions.add(Permission.objects.get(
            content_type__app_label="credentials", codename="issue_school_certificate",
        ))
        with self.settings(SWEEP_CERTIFICATE_SIGNATORY_VERSION="", SWEEP_CERTIFICATE_HEAD_OF_LEARNING=""):
            self.assertIn("approved signatory version", verify(
                issuers=[self.marker.username], certificate_issuance_open=True,
            ))
