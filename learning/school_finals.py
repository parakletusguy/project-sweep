"""ParaLearn school finals. Publishing an exam does not grant learner access."""

from decimal import Decimal
import re
import uuid

from django.conf import settings
from django.core.exceptions import PermissionDenied
from django.db import IntegrityError, transaction

from .assessment_services import (
    AssessmentResultError,
    PARALEARN_COMPLETION_EVENT,
    _parse_correlation,
    _parse_datetime,
    _parse_percentage,
    _text,
)
from .models import (
    CourseAssessmentAttempt,
    CourseProgress,
    ParaLearnLearnerIdentity,
    SchoolEnrollment,
    SchoolFinalAttempt,
    SchoolFinalEvent,
    SchoolFinalReview,
)
from .paralearn import ParaLearnClient, payload_sha256
from .school_releases import access_for, release_for, reviewer_allowed
from .services import _create_school_enrollment

GRADED_EVENT = "exam.attempt.graded"
ReviewKind = SchoolFinalReview.Kind
REVIEW_TRANSITIONS = {
    ReviewKind.MARKED: {None, ReviewKind.RETURNED, ReviewKind.CORRECTED},
    ReviewKind.APPROVED: {ReviewKind.MARKED},
    ReviewKind.RETURNED: {ReviewKind.MARKED, ReviewKind.APPEAL},
    ReviewKind.APPEAL: {ReviewKind.APPROVED, ReviewKind.UPHELD},
    ReviewKind.UPHELD: {ReviewKind.APPEAL},
}


def _requirements(enrollment, curriculum):
    required = dict(enrollment.curriculum_requirements.values_list("course_id", "course__course_code"))
    if frozenset(required.values()) != curriculum.course_codes or len(required) != len(curriculum.course_codes):
        return set()
    return set(required)


def courses_verified(enrollment, required_ids):
    if not required_ids:
        return False
    required_ids = set(required_ids)
    completed = set(CourseProgress.objects.filter(
        user_id=enrollment.user_id, course_id__in=required_ids,
        status=CourseProgress.Status.COMPLETED,
    ).values_list("course_id", flat=True))
    verified = set(CourseAssessmentAttempt.objects.filter(
        user_id=enrollment.user_id, course_id__in=required_ids, passed=True,
        status=CourseAssessmentAttempt.Status.PASSED, result_verified_at__isnull=False,
    ).values_list("course_id", flat=True).distinct())
    return required_ids == completed == verified


def enrollment_ready(enrollment, curriculum):
    return courses_verified(enrollment, _requirements(enrollment, curriculum))


@transaction.atomic
def enroll_in_final_school(user, school):
    """Enroll through the approved curriculum and the school's release mode."""
    school = type(school).objects.select_for_update().get(pk=school.pk)
    release = access_for(user, school)
    if release is None or release.mode == "open" and not school.accepts_enrollment:
        raise PermissionDenied("School enrolment is closed.")
    curriculum = release.curriculum
    active = list(school.active_courses.values_list("course_code", "paralearn_assessment_id"))
    if (len(active) != len(curriculum.course_codes)
            or {code for code, _ in active} != curriculum.course_codes
            or school.passing_score != curriculum.passing_score):
        raise AssessmentResultError("The current school does not match the approved curriculum and pass mark.")
    if release.mode == "open" and (any(not exam_id for _, exam_id in active)
                                    or len({exam_id for _, exam_id in active}) != len(active)):
        raise AssessmentResultError("The school's course assessments are not fully connected.")
    existing = SchoolEnrollment.objects.filter(user=user, school=school).first()
    if existing:
        if not _requirements(existing, curriculum):
            raise AssessmentResultError("The learner's enrolled curriculum does not match the approved release.")
        return existing, False
    return _create_school_enrollment(user, school)


def launch_school_final(user, school):
    release = access_for(user, school)
    if not release:
        raise PermissionDenied("The school final is unavailable.")
    with transaction.atomic():
        enrollment = SchoolEnrollment.objects.select_for_update().filter(user=user, school=school).first()
        required_ids = _requirements(enrollment, release.curriculum) if enrollment else set()
        if not enrollment or not courses_verified(enrollment, required_ids):
            raise PermissionDenied("Complete and pass the CBTs for all required courses first.")
        is_pilot_test = (release.curriculum.code == "DCS" and settings.PARALEARN_DCS_COURSE_PILOT_ONLY) or (
            CourseAssessmentAttempt.objects.filter(
                user=user, course_id__in=required_ids, is_pilot_test=True, passed=True,
                status=CourseAssessmentAttempt.Status.PASSED, result_verified_at__isnull=False,
            ).exists()
        )
        attempt, _ = SchoolFinalAttempt.objects.get_or_create(
            enrollment=enrollment, provider_exam_id=release.exam_id,
            defaults={"exam_code": release.curriculum.exam_code, "curriculum_version": release.curriculum.version,
                      "passing_score": release.curriculum.passing_score, "required_course_ids": sorted(required_ids),
                      "is_pilot_test": is_pilot_test},
        )
        if attempt.curriculum_version != release.curriculum.version or set(attempt.required_course_ids) != required_ids:
            raise AssessmentResultError("The saved attempt belongs to a different curriculum version.")
        if attempt.submitted_at or attempt.result_disputed:
            raise PermissionDenied("The school final has already been submitted.")
        if is_pilot_test and not attempt.is_pilot_test:
            attempt.is_pilot_test = True
            attempt.save(update_fields=["is_pilot_test"])
        identity, _ = ParaLearnLearnerIdentity.objects.get_or_create(user=user)
    launch = ParaLearnClient().provision_candidate(
        exam_id=attempt.provider_exam_id, user=user, attempt_id=attempt.pk,
        student_id=attempt.provider_student_id, learner_id=identity.external_id,
    )
    with transaction.atomic():
        attempt = SchoolFinalAttempt.objects.select_for_update().get(pk=attempt.pk)
        if attempt.submitted_at or attempt.result_disputed:
            raise PermissionDenied("The school final has already been submitted.")
        if attempt.provider_candidate_id and attempt.provider_candidate_id != launch.provider_candidate_id:
            raise AssessmentResultError("ParaLearn returned a different candidate for the existing school attempt.")
        if not attempt.provider_candidate_id:
            attempt.provider_candidate_id = launch.provider_candidate_id
            attempt.save(update_fields=["provider_candidate_id"])
    return launch.launch_url


def is_school_event(payload):
    code = payload.get("examCode")
    if payload.get("event") == GRADED_EVENT or (
        isinstance(code, str) and re.fullmatch(r"SWEEP-[A-Z][A-Z0-9]{1,7}-FINAL", code)
    ):
        return True
    try:
        reference = uuid.UUID(str(payload.get("externalAttemptId")))
    except ValueError:
        return False
    return SchoolFinalAttempt.objects.filter(pk=reference).exists()


@transaction.atomic
def process_school_event(*, payload, raw_payload, event_id):
    """Apply an event after the shared webhook has authenticated its raw bytes."""
    try:
        applied, is_pilot_test = _apply_school_event(payload, raw_payload, event_id)
        if (applied and is_pilot_test and settings.PARALEARN_DCS_COURSE_PILOT_ONLY
                and not settings.PARALEARN_PILOT_WEBHOOK_URL
                and payload.get("event") == GRADED_EVENT and payload.get("examCode") == "SWEEP-DCS-FINAL"
                and payload.get("examId") == settings.PARALEARN_PILOT_REPLAY_EXAM_ID):
            replay_applied, _ = _apply_school_event(payload, raw_payload, event_id)
            if replay_applied:
                raise AssessmentResultError("The pilot grade replay was not recognized as a duplicate.")
        return applied
    except IntegrityError as exc:
        raise AssessmentResultError("This school result conflicts with an existing attempt.") from exc


def _apply_school_event(payload, raw_payload, event_id):
    kind = _text(payload, "event")
    if kind not in {PARALEARN_COMPLETION_EVENT, GRADED_EVENT} or _text(payload, "eventId") != event_id:
        raise AssessmentResultError("Unexpected school result event or mismatched event ID.")
    if _text(payload, "status") != "SUBMITTED":
        raise AssessmentResultError("The school exam result must be submitted.")
    try:
        timestamp = _parse_datetime(payload.get("timestamp"), "timestamp")
        submitted = _parse_datetime(payload.get("submittedAt"), "submittedAt")
    except ValueError as exc:
        raise AssessmentResultError("The school result timestamps are invalid.") from exc
    if timestamp < submitted:
        raise AssessmentResultError("A school result cannot predate submission.")
    reference, student_id = _parse_correlation(payload)
    provider_attempt_id = _text(payload, "attemptId")
    try:
        attempt = SchoolFinalAttempt.objects.select_for_update().get(pk=reference)
    except SchoolFinalAttempt.DoesNotExist as exc:
        raise AssessmentResultError("No SWEEP school final attempt matches this result.") from exc
    if (not attempt.provider_candidate_id or attempt.provider_exam_id != _text(payload, "examId")
            or attempt.exam_code != _text(payload, "examCode") or attempt.provider_student_id != student_id):
        raise AssessmentResultError("School final exam or candidate identity mismatch.")
    learner_id = ParaLearnLearnerIdentity.objects.filter(user_id=attempt.enrollment.user_id).values_list(
        "external_id", flat=True
    ).first()
    if learner_id is None:
        raise AssessmentResultError("The school final has no mapped learner identity.")
    metadata = payload.get("metadata") or {}
    if metadata.get("sweepLearnerId") not in (None, str(learner_id), str(student_id)):
        raise AssessmentResultError("School final learner identity mismatch.")
    if attempt.provider_attempt_id not in (None, provider_attempt_id):
        raise AssessmentResultError("School final provider attempt identity mismatch.")
    if CourseAssessmentAttempt.objects.filter(provider_attempt_id=provider_attempt_id).exists():
        raise AssessmentResultError("The provider attempt is already linked to a course.")
    if attempt.submitted_at not in (None, submitted):
        raise AssessmentResultError("School final submission timestamp changed.")

    score = None
    if kind == GRADED_EVENT:
        if _parse_percentage(payload.get("totalMarks")) != 100:
            raise AssessmentResultError("The school final must have 100 available marks.")
        score = _parse_percentage(payload.get("score"))
        if score != _parse_percentage(payload.get("percentage")) or score != score.quantize(Decimal("0.01")):
            raise AssessmentResultError("School final marks and percentage are inconsistent.")

    digest = payload_sha256(raw_payload)
    event, created = SchoolFinalEvent.objects.get_or_create(
        event_id=event_id,
        defaults={"attempt": attempt, "digest": digest, "kind": kind,
                  "score": score, "provider_timestamp": timestamp},
    )
    if not created:
        if event.attempt_id != attempt.id or event.digest != digest:
            raise AssessmentResultError("Webhook event ID was reused with a different payload.")
        event.replay_count += 1
        event.save(update_fields=["replay_count"])
        return False, attempt.is_pilot_test
    attempt.provider_attempt_id = provider_attempt_id
    attempt.submitted_at = submitted
    if score is not None and (attempt.graded_at is None or timestamp >= attempt.graded_at):
        if attempt.graded_at is None:
            attempt.score, attempt.graded_at = score, timestamp
        elif attempt.score != score:
            attempt.result_disputed = True
        elif not attempt.result_disputed:
            attempt.graded_at = timestamp
    attempt.save(update_fields=["provider_attempt_id", "submitted_at", "score", "graded_at", "result_disputed"])
    return True, attempt.is_pilot_test


def grade_for_reconciliation(attempt):
    """Choose the latest signed grade if its timestamp identifies an unambiguous score."""
    grades = attempt.events.filter(
        kind=GRADED_EVENT, score__isnull=False, provider_timestamp__gte=attempt.graded_at,
    ).order_by("-provider_timestamp", "-id")
    candidate = grades.first()
    if candidate and not grades.filter(provider_timestamp=candidate.provider_timestamp).exclude(
        score=candidate.score,
    ).exists():
        return candidate
    return None


@transaction.atomic
def reconcile_grade(*, attempt_id, reviewer, event_id, reason):
    attempt = SchoolFinalAttempt.objects.select_for_update().get(pk=attempt_id)
    release = release_for(attempt.enrollment.school.code)
    if (not reviewer.is_staff or not reviewer.has_perm("learning.moderate_school_final")
            or reviewer.pk == attempt.enrollment.user_id or not reviewer_allowed(release, reviewer, "moderators")):
        raise PermissionDenied("You are not assigned to reconcile this school's grade.")
    if not attempt.result_disputed:
        raise AssessmentResultError("The school result is not awaiting grade reconciliation.")
    marker = attempt.reviews.filter(kind=ReviewKind.MARKED).order_by("-id").first()
    if marker and marker.actor_id == reviewer.pk:
        raise PermissionDenied("The examiner may not reconcile a result they marked.")
    if attempt.reviews.order_by("-id").values_list("kind", flat=True).first() == ReviewKind.APPEAL:
        prior = attempt.reviews.filter(kind__in=(ReviewKind.APPROVED, ReviewKind.UPHELD)).last()
        if prior and prior.actor_id == reviewer.pk:
            raise PermissionDenied("Appeals require a different moderator.")
    reason = reason.strip()
    if not reason or len(reason) > 2000:
        raise AssessmentResultError("Record the supporting evidence and reason in 2,000 characters or less.")
    candidate = grade_for_reconciliation(attempt)
    if not candidate or candidate.event_id != event_id:
        raise AssessmentResultError("Refresh this page and confirm the latest unambiguous signed grade.")
    attempt.score = candidate.score
    attempt.graded_at = candidate.provider_timestamp
    attempt.result_disputed = False
    attempt.save(update_fields=["score", "graded_at", "result_disputed"])
    return SchoolFinalReview.objects.create(
        attempt=attempt, actor=reviewer, kind=ReviewKind.CORRECTED, reason=reason, source_event=candidate,
    )


def certificate_eligible(attempt):
    """Calculate current eligibility. Certificate issuance has a separate release gate."""
    latest = attempt.reviews.order_by("-id").values_list("kind", flat=True).first()
    return bool(
        attempt.graded_at and not attempt.result_disputed
        and attempt.score is not None and attempt.score >= attempt.passing_score
        and latest in {ReviewKind.APPROVED, ReviewKind.UPHELD}
        and courses_verified(attempt.enrollment, attempt.required_course_ids)
    )


@transaction.atomic
def request_appeal(*, attempt_id, learner, reason):
    attempt = SchoolFinalAttempt.objects.select_for_update().get(
        pk=attempt_id, enrollment__user=learner,
    )
    reason = reason.strip()
    if not reason or len(reason) > 2000:
        raise AssessmentResultError("Give the reason for your appeal in 2,000 characters or less.")
    if attempt.result_disputed or attempt.reviews.filter(kind=ReviewKind.APPEAL).exists():
        raise AssessmentResultError("This result already has an appeal or is under review.")
    latest = attempt.reviews.order_by("-id").values_list("kind", flat=True).first()
    if latest != ReviewKind.APPROVED:
        raise AssessmentResultError("Only a moderated result can be appealed.")
    return SchoolFinalReview.objects.create(attempt=attempt, actor=learner, kind=ReviewKind.APPEAL, reason=reason)


def _require_review_transition(attempt, reviewer, kind, latest):
    if attempt.graded_at is None or attempt.result_disputed:
        raise AssessmentResultError("This attempt does not have an undisputed signed grade.")
    previous_kind = latest.kind if latest else None
    if previous_kind not in REVIEW_TRANSITIONS[kind]:
        raise AssessmentResultError("This decision is unavailable in the current review state.")
    if kind in {ReviewKind.APPROVED, ReviewKind.RETURNED, ReviewKind.UPHELD}:
        marker_id = attempt.reviews.filter(kind=ReviewKind.MARKED).order_by("-id").values_list("actor_id", flat=True).first()
        if marker_id == reviewer.pk:
            raise PermissionDenied("The examiner may not moderate their own marking.")
    if kind == ReviewKind.UPHELD or (kind == ReviewKind.RETURNED and previous_kind == ReviewKind.APPEAL):
        original_moderator_id = attempt.reviews.filter(
            kind__in=(ReviewKind.APPROVED, ReviewKind.UPHELD)
        ).order_by("-id").values_list("actor_id", flat=True).first()
        if original_moderator_id == reviewer.pk:
            raise PermissionDenied("Appeals require a different moderator.")


def available_review_choices(attempt, reviewer, choices, latest):
    """Narrow staff choices to the decisions available at the displayed review state."""
    available = []
    for kind, label in choices:
        try:
            _require_review_transition(attempt, reviewer, kind, latest)
        except (AssessmentResultError, PermissionDenied):
            continue
        available.append((kind, label))
    return available


@transaction.atomic
def review_result(*, attempt_id, reviewer, kind, reason):
    permissions = {
        ReviewKind.MARKED: "learning.attest_school_final_marks",
        ReviewKind.APPROVED: "learning.moderate_school_final",
        ReviewKind.RETURNED: "learning.moderate_school_final",
        ReviewKind.APPEAL: "learning.moderate_school_final",
        ReviewKind.UPHELD: "learning.moderate_school_final",
    }
    if kind not in permissions or not reviewer.is_staff or not reviewer.has_perm(permissions[kind]):
        raise PermissionDenied("You do not have permission for that school final decision.")
    attempt = SchoolFinalAttempt.objects.select_for_update().get(pk=attempt_id)
    if reviewer.pk == attempt.enrollment.user_id:
        raise PermissionDenied("A learner cannot review their own final.")
    release = release_for(attempt.enrollment.school.code)
    staff_role = "examiners" if kind == ReviewKind.MARKED else "moderators"
    if not reviewer_allowed(release, reviewer, staff_role):
        raise PermissionDenied("You are not assigned to review this school's final.")
    reason = reason.strip()
    if not reason or len(reason) > 2000:
        raise AssessmentResultError("Record the supporting evidence and reason in 2,000 characters or less.")
    latest = attempt.reviews.order_by("-id").first()
    _require_review_transition(attempt, reviewer, kind, latest)
    return SchoolFinalReview.objects.create(attempt=attempt, actor=reviewer, kind=kind, reason=reason)
