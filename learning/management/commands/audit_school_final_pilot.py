"""Read persisted SWEEP and ParaLearn evidence for a named school pilot."""

import json

from django.core.management.base import BaseCommand, CommandError
from django.utils import timezone

from credentials.models import Certificate, SchoolCertificateIssuance
from credentials.school_certificates import school_certificate_verification
from learning.assessment_services import AssessmentResultError, parse_result_slip
from learning.models import SchoolEnrollment
from learning.paralearn import ParaLearnClient, ParaLearnError
from learning.school_finals import (
    GRADED_EVENT, PARALEARN_COMPLETION_EVENT, ReviewKind, _requirements, certificate_eligible, courses_verified,
)
from learning.school_releases import release_for


class Command(BaseCommand):
    help = "Report pilot milestones from stored evidence without exporting learner identities or exam content."

    def add_arguments(self, parser):
        parser.add_argument("--school", default="DCS")
        parser.add_argument("--passing", required=True, help="Configured pilot username for the passing case.")
        parser.add_argument("--failing", required=True, help="Configured pilot username for the failing case.")
        parser.add_argument("--incomplete", required=True, help="Configured pilot username with unfinished courses.")
        parser.add_argument("--provider", action="store_true", help="Cross-check graded cases against ParaLearn result slips.")
        parser.add_argument("--require-complete", action="store_true", help="Exit nonzero if pilot evidence is incomplete.")

    def handle(self, *args, **options):
        code = options["school"]
        release = release_for(code)
        names = {case: options[case] for case in ("passing", "failing", "incomplete")}
        if (not release or release.mode != "pilot"
                or len(set(names.values())) != len(names) or not set(names.values()) <= release.learners):
            raise CommandError("Choose a configured pilot and three distinct usernames on its allowlist.")
        enrollments = SchoolEnrollment.objects.select_related("school", "user").filter(
            school__code=code, user__username__in=names.values(),
        )
        by_name = {enrollment.user.get_username(): enrollment for enrollment in enrollments}
        client = ParaLearnClient() if options["provider"] else None
        checks = {}
        for kind, name in names.items():
            checks[kind] = self.check_case(release, by_name.get(name), kind, client)
        ready = all(all(case.values()) for case in checks.values())
        self.stdout.write(json.dumps({
            "school": code,
            "curriculum_version": release.curriculum.version,
            "checked_at": timezone.now().isoformat(),
            "authenticated_provider_cross_check_requested": client is not None,
            "evidence_complete": ready,
            "checks": checks,
        }, indent=2))
        if options["require_complete"] and not ready:
            raise CommandError("One or more school-final pilot checks are incomplete.")

    @staticmethod
    def check_case(release, enrollment, kind, client):
        required = _requirements(enrollment, release.curriculum) if enrollment else set()
        completed = bool(enrollment and courses_verified(enrollment, required))
        attempt = enrollment.final_attempts.filter(provider_exam_id=release.exam_id).first() if enrollment else None
        certificates = Certificate.objects.filter(user_id=enrollment.user_id, school_id=enrollment.school_id) if enrollment else Certificate.objects.none()
        if kind == "incomplete":
            return {
                "approved_curriculum_enrolment": bool(required),
                "required_courses_incomplete": bool(required) and not completed,
                "school_exam_not_launched": bool(required) and attempt is None,
                "certificate_not_issued": bool(required) and not certificates.exists(),
            }
        checks = {
            "verified_course_passes": completed,
            "attempt_matches_curriculum_and_candidate": False,
            "signed_submission": False,
            "signed_grade_matches_saved_score": False,
            "independent_moderation": False,
            "expected_academic_outcome": False,
            "certificate_matches_expected_outcome": False,
            "authenticated_paralearn_grade_matches": False,
        }
        if kind == "passing":
            checks["signed_delivery_replayed"] = False
        if not attempt:
            return checks
        checks["attempt_matches_curriculum_and_candidate"] = bool(
            attempt.curriculum_version == release.curriculum.version and required
            and set(attempt.required_course_ids) == required and attempt.exam_code == release.curriculum.exam_code
            and attempt.passing_score == release.curriculum.passing_score
            and attempt.provider_candidate_id and attempt.provider_attempt_id
        )
        checks["signed_submission"] = bool(
            attempt.submitted_at and attempt.events.filter(kind=PARALEARN_COMPLETION_EVENT).exists()
        )
        grade = attempt.events.filter(
            kind=GRADED_EVENT, score=attempt.score, provider_timestamp=attempt.graded_at,
        )
        checks["signed_grade_matches_saved_score"] = bool(
            attempt.graded_at and not attempt.result_disputed and attempt.score is not None and grade.exists()
        )
        if kind == "passing":
            checks["signed_delivery_replayed"] = attempt.events.filter(replay_count__gt=0).exists()
        marker = attempt.reviews.filter(kind=ReviewKind.MARKED).last()
        latest = attempt.reviews.last()
        checks["independent_moderation"] = bool(
            marker and latest and latest.kind in {ReviewKind.APPROVED, ReviewKind.UPHELD}
            and marker.pk < latest.pk and marker.actor_id != latest.actor_id
            and enrollment.user_id not in {marker.actor_id, latest.actor_id}
        )
        eligible = certificate_eligible(attempt)
        if kind == "passing":
            checks["expected_academic_outcome"] = eligible
            issuance = SchoolCertificateIssuance.objects.select_related("certificate").filter(attempt=attempt).first()
            checks["certificate_matches_expected_outcome"] = bool(
                issuance and issuance.certificate.user_id == enrollment.user_id
                and issuance.certificate.school_id == enrollment.school_id
                and issuance.approved_review.attempt_id == attempt.pk
                and issuance.signatory_version and issuance.head_of_learning_name
                and bytes(issuance.png_bytes).startswith(b"\x89PNG\r\n\x1a\n")
                and bytes(issuance.pdf_bytes).startswith(b"%PDF-")
                and school_certificate_verification(issuance.certificate)[1]
            )
        else:
            checks["expected_academic_outcome"] = bool(
                not eligible and checks["independent_moderation"]
                and attempt.score is not None and attempt.score < attempt.passing_score
            )
            checks["certificate_matches_expected_outcome"] = not certificates.exists()
        if client and checks["signed_grade_matches_saved_score"] and attempt.provider_attempt_id:
            checks["authenticated_paralearn_grade_matches"] = Command.check_provider(client, attempt)
        return checks

    @staticmethod
    def check_provider(client, attempt):
        try:
            slip = parse_result_slip(
                client.fetch_result(attempt_reference=attempt.provider_attempt_id), expected_attempt_id=attempt.pk,
            )
        except (AssessmentResultError, ParaLearnError, ValueError):
            return False
        return bool(
            slip.status == "SUBMITTED" and slip.final_result
            and slip.student_id == attempt.provider_student_id and slip.exam_id == attempt.provider_exam_id
            and slip.provider_attempt_id == attempt.provider_attempt_id
            and slip.final_result.percentage == attempt.score
        )
