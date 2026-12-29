"""Read-only validation of the school release gates and provider inventory."""

from collections import Counter
from pathlib import Path

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError

from credentials.school_certificates import CertificateIssuanceError, load_approved_signatories
from learning.paralearn import ParaLearnClient, ParaLearnError
from learning.school_releases import (
    SchoolReleaseError, configured_releases, parse_releases, transport_ready,
)
from schools.models import School


class Command(BaseCommand):
    help = "Verify configured school final releases against SWEEP and optionally the live ParaLearn API."

    def add_arguments(self, parser):
        parser.add_argument("--school", action="append", help="Check only the named school code. Repeat to check a batch.")
        parser.add_argument("--provider", action="store_true", help="Also verify the matching exams in ParaLearn.")
        parser.add_argument("--workspace", help="With --provider, require the documented ParaLearn workspace ID.")
        parser.add_argument(
            "--proposed-config", type=Path,
            help="Check a candidate school release JSON file before opening the selected schools' enrolment.",
        )

    def handle(self, *args, **options):
        if options["workspace"] and not options["provider"]:
            raise CommandError("--workspace requires --provider.")
        proposal = options["proposed_config"]
        try:
            releases = configured_releases()
            if proposal is not None:
                releases = self.check_proposal(proposal, options["school"], releases)
        except SchoolReleaseError as exc:
            raise CommandError(str(exc)) from exc
        if not releases:
            raise CommandError("No school releases are configured.")
        selected = options["school"] or sorted(releases)
        unknown = set(selected) - releases.keys()
        if unknown:
            raise CommandError(f"No release configuration for {', '.join(sorted(unknown))}.")
        schools = School.objects.in_bulk(selected, field_name="code")
        failures = []
        client = ParaLearnClient() if options["provider"] else None
        for code in sorted(set(selected)):
            try:
                release = releases[code]
                course_exams = self.check_school(schools.get(code), release, before_enrolment=proposal is not None)
                if client is not None:
                    self.check_provider(client, release, course_exams, options["workspace"])
            except (CertificateIssuanceError, CommandError, ParaLearnError) as exc:
                failures.append(code)
                self.stderr.write(f"{code}: {exc}")
            else:
                provider = " and ParaLearn exam checks passed" if client else " checks passed"
                state = "proposed open" if proposal is not None else release.mode
                self.stdout.write(f"{code}: {state}, {len(course_exams)} courses; LMS{provider}.")
        if failures:
            raise CommandError(f"{len(failures)} school releases failed validation.")

    @staticmethod
    def check_proposal(path, selected, current):
        if not selected:
            raise CommandError("Select each school in the proposed batch with --school.")
        try:
            proposed = parse_releases(path.read_text(encoding="utf-8-sig"))
        except (OSError, UnicodeError) as exc:
            raise CommandError("Could not read the proposed school release JSON file.") from exc
        for code in sorted((current.keys() | proposed.keys()) - set(selected)):
            if code not in current and proposed[code].mode == "closed":
                continue
            if current.get(code) != proposed.get(code):
                raise CommandError(f"The proposal changes an unselected release for {code}.")
        for code in selected:
            if code not in proposed or proposed[code].mode != "open":
                raise CommandError(f"The proposal must set the selected school {code} to open.")
            if code in current and current[code].mode == "open":
                raise CommandError(f"The current school release for {code} is already open.")
        return proposed

    @staticmethod
    def check_school(school, release, *, before_enrolment=False):
        curriculum = release.curriculum
        if curriculum.code == "DCS" and release.mode == "open" and settings.PARALEARN_DCS_COURSE_PILOT_ONLY:
            raise CommandError("The DCS course assessments are still restricted to the pilot roster.")
        if not school or not school.is_active or school.is_historical:
            raise CommandError("No active SWEEP school matches the release.")
        if school.passing_score != curriculum.passing_score:
            raise CommandError("The SWEEP school pass mark differs from the approved curriculum.")
        rows = list(school.active_courses.values_list("course_code", "paralearn_assessment_id"))
        exams = dict(rows)
        if set(exams) != curriculum.course_codes or len(exams) != len(rows):
            raise CommandError("Active SWEEP courses differ from the approved curriculum.")
        missing = [code for code, exam_id in exams.items() if not exam_id]
        if missing:
            raise CommandError(f"Course bindings are missing for {', '.join(sorted(missing))}.")
        if len(set(exams.values())) != len(exams) or release.exam_id in exams.values():
            raise CommandError("The school and course exam IDs must be distinct.")
        if release.mode != "closed" and not transport_ready():
            raise CommandError("ParaLearn launch and signed result delivery must both be configured.")
        if before_enrolment and school.enrollment_open:
            raise CommandError("The proposed batch requires public enrolment to still be closed.")
        if not before_enrolment and school.enrollment_open != (release.mode == "open"):
            raise CommandError("The school's public enrolment switch does not match its release mode.")
        if release.mode != "closed":
            Command.check_people(release)
        if release.certificate_issuance_open:
            load_approved_signatories()
        return exams

    @staticmethod
    def check_people(release):
        if release.moderators is not None and len(release.moderators) < 2:
            raise CommandError("Assign a second moderator so an independent reviewer can resolve an appeal.")
        User = get_user_model()
        roles = {
            "examiners": (release.examiners, "learning.attest_school_final_marks"),
            "moderators": (release.moderators, "learning.moderate_school_final"),
            "issuers": (release.issuers, "credentials.issue_school_certificate"),
        }
        names = release.learners.union(*(members or () for members, _ in roles.values()))
        accounts = User.objects.filter(is_active=True, **{f"{User.USERNAME_FIELD}__in": names})
        by_name = {account.get_username(): account for account in accounts}
        if release.learners - by_name.keys():
            raise CommandError("A named pilot learner is missing or inactive.")
        for role, (members, permission) in roles.items():
            for name in members or ():
                account = by_name.get(name)
                if not account or not account.is_staff or not account.has_perms((
                    "learning.view_schoolfinalattempt", permission,
                )):
                    raise CommandError(f"A named member of {role} lacks an active staff account or the required permissions.")

    @staticmethod
    def check_provider(client, release, course_exams, workspace):
        final = client.fetch_exam(release.exam_id)
        actual_workspace = final.get("workspaceId")
        if not isinstance(actual_workspace, str) or not actual_workspace or workspace and workspace != actual_workspace:
            raise CommandError("The school final is outside the expected ParaLearn workspace.")
        if (
            final.get("id") != release.exam_id or final.get("accessCode") != release.curriculum.exam_code
            or final.get("isPublished") is not True or final.get("accessType") != "ROSTER_ONLY"
            or final.get("showResultAfter") is not False or final.get("totalMarks") != 100
        ):
            raise CommandError("The live school final does not match its published roster-only configuration.")
        questions = final.get("questions")
        if not isinstance(questions, list) or any(
            not isinstance(link, dict) or not isinstance(link.get("question"), dict)
            for link in questions
        ):
            raise CommandError("ParaLearn did not return the final's question structure.")
        types = Counter((link["question"].get("type"), link["question"].get("marks")) for link in questions)
        if types != {("MCQ", 1): 40, ("SHORT_ESSAY", 5): 6, ("LONG_ESSAY", 15): 2}:
            raise CommandError("The final must contain 40 MCQs, six short answers and two essays for 100 marks.")
        for code, exam_id in sorted(course_exams.items()):
            course = client.fetch_exam(exam_id)
            if (
                course.get("workspaceId") != actual_workspace or course.get("id") != exam_id
                or course.get("accessCode") != code or course.get("isPublished") is not True
                or not course.get("questions")
            ):
                raise CommandError(f"{code}: live course CBT is not published in the expected workspace.")
            if (release.curriculum.code == "DCS" and release.mode == "pilot"
                    and course.get("accessType") != "ROSTER_ONLY"):
                raise CommandError(f"{code}: DCS pilot course CBTs require roster-only access in ParaLearn.")
