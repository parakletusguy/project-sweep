"""Management command to inspect and map ParaLearn CBT assessment IDs across all SWEEP courses.

Usage examples:
    # Inspect current mapping status:
    python manage.py map_paralearn_assessments --status

    # Populate mock/staging IDs (e.g. pl-cbt-swp-001) for dev/test:
    python manage.py map_paralearn_assessments --set-mock

    # Import production ParaLearn exam IDs from a JSON mapping file:
    python manage.py map_paralearn_assessments --from-json path/to/mapping.json
"""

import json
from pathlib import Path
import re

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from courses.models import Course


class Command(BaseCommand):
    help = "Inspect and map ParaLearn CBT assessment IDs across SWEEP courses."

    def add_arguments(self, parser):
        parser.add_argument(
            "--status",
            action="store_true",
            help="Display the current ParaLearn assessment ID configuration for all courses.",
        )
        parser.add_argument(
            "--set-mock",
            action="store_true",
            help="Assign deterministic mock assessment IDs (e.g. pl-cbt-swp-001) to courses with empty IDs.",
        )
        parser.add_argument(
            "--prefix",
            type=str,
            default="pl-cbt-",
            help="Prefix to use with --set-mock (default: 'pl-cbt-').",
        )
        parser.add_argument(
            "--from-json",
            type=Path,
            help="Path to a JSON file containing course_code -> examId mappings.",
        )
        parser.add_argument(
            "--clear",
            action="store_true",
            help="Clear paralearn_assessment_id across all courses.",
        )
        parser.add_argument(
            "--preserve-existing", action="store_true",
            help="Validate and add only new bindings without overwriting existing course mappings.",
        )
        parser.add_argument(
            "--dry-run", action="store_true",
            help="With --preserve-existing, validate the import and report pending bindings without writing.",
        )

    def handle(self, *args, **options):
        courses = Course.objects.all().order_by("order", "course_code")
        if options["preserve_existing"] and (
            not options["from_json"] or options["clear"] or options["set_mock"] or options["status"]
        ):
            raise CommandError("--preserve-existing requires --from-json without another operation.")
        if options["dry_run"] and not options["preserve_existing"]:
            raise CommandError("--dry-run requires --preserve-existing.")

        if options["clear"]:
            with transaction.atomic():
                count = courses.exclude(paralearn_assessment_id="").update(paralearn_assessment_id="")
            self.stdout.write(self.style.WARNING(f"Cleared ParaLearn assessment IDs for {count} courses."))
            return

        if options["from_json"]:
            json_path = options["from_json"].resolve()
            if not json_path.is_file():
                raise CommandError(f"Mapping file not found: {json_path}")
            try:
                data = json.loads(json_path.read_text(encoding="utf-8"))
            except Exception as exc:
                raise CommandError(f"Invalid JSON file: {exc}") from exc

            if options["preserve_existing"]:
                self._add_bindings(data, dry_run=options["dry_run"])
                return
            # Support both {"SWP-001": "id_1"} and [{"course_code": "SWP-001", "exam_id": "id_1"}]
            mapping = {}
            if isinstance(data, dict):
                mapping = data
            elif isinstance(data, list):
                for item in data:
                    code = item.get("course_code") or item.get("code")
                    exam_id = item.get("exam_id") or item.get("paralearn_assessment_id") or item.get("examId")
                    if code and exam_id:
                        mapping[code] = str(exam_id).strip()

            updated = 0
            with transaction.atomic():
                for course in courses:
                    if course.course_code in mapping:
                        new_id = mapping[course.course_code]
                        if course.paralearn_assessment_id != new_id:
                            course.paralearn_assessment_id = new_id
                            course.save(update_fields=["paralearn_assessment_id"])
                            updated += 1

            self.stdout.write(self.style.SUCCESS(f"Successfully mapped {updated} courses from JSON file."))
            return

        if options["set_mock"]:
            prefix = options["prefix"]
            updated = 0
            with transaction.atomic():
                for course in courses:
                    code = (course.course_code or f"swp-{course.order:03d}").lower()
                    mock_id = f"{prefix}{code}"
                    if not course.paralearn_assessment_id:
                        course.paralearn_assessment_id = mock_id
                        course.save(update_fields=["paralearn_assessment_id"])
                        updated += 1
            self.stdout.write(self.style.SUCCESS(f"Assigned mock ParaLearn assessment IDs to {updated} courses."))
            return

        # Default / --status: Print configuration table
        self.stdout.write("\n" + "=" * 70)
        self.stdout.write("SWEEP COURSES: PARALEARN ASSESSMENT ID STATUS")
        self.stdout.write("=" * 70)

        configured_count = 0
        unconfigured_count = 0

        for course in courses:
            code = course.course_code or "---"
            exam_id = course.paralearn_assessment_id
            if exam_id:
                configured_count += 1
                status_str = self.style.SUCCESS(f"[OK] {exam_id}")
            else:
                unconfigured_count += 1
                status_str = self.style.WARNING("[--] [not configured yet]")

            self.stdout.write(f"[{code:7}] {course.title[:38]:38} -> {status_str}")

        self.stdout.write("-" * 70)
        self.stdout.write(
            f"Total: {courses.count()} courses | "
            f"Configured: {configured_count} | "
            f"Unconfigured: {unconfigured_count}\n"
        )

    @transaction.atomic
    def _add_bindings(self, mapping, *, dry_run):
        if not isinstance(mapping, dict) or not mapping or any(
            not re.fullmatch(r"SWP-\d{3}", code) or not isinstance(exam_id, str)
            or not re.fullmatch(r"exam_[A-Za-z0-9_-]{1,195}", exam_id)
            for code, exam_id in mapping.items()
        ):
            raise CommandError("Expected a non-empty JSON object of SWEEP course codes and ParaLearn exam IDs.")
        exam_ids = set(mapping.values())
        if len(mapping) != len(exam_ids):
            raise CommandError("A ParaLearn exam ID appears under more than one course in the import.")
        courses = Course.objects.order_by("pk").only(
            "course_code", "is_active", "paralearn_assessment_id",
        )
        if not dry_run:
            courses = courses.select_for_update()
        targets = {}
        for course in courses:
            if course.course_code in mapping:
                if not course.is_active or course.course_code in targets:
                    raise CommandError(f"{course.course_code}: expected one active course.")
                targets[course.course_code] = course
            if (course.paralearn_assessment_id in exam_ids
                    and course.paralearn_assessment_id != mapping.get(course.course_code)):
                raise CommandError(f"The import would reuse a ParaLearn exam already bound to {course.course_code}.")
        if mapping.keys() != targets.keys():
            raise CommandError(f"These course codes are missing: {', '.join(sorted(mapping.keys() - targets.keys()))}.")
        pending = []
        for code, exam_id in mapping.items():
            course = targets[code]
            if course.paralearn_assessment_id == exam_id:
                continue
            if course.paralearn_assessment_id:
                raise CommandError(f"{code}: this import would overwrite an existing assessment binding.")
            course.paralearn_assessment_id = exam_id
            pending.append(course)
        if not dry_run:
            Course.objects.bulk_update(pending, ["paralearn_assessment_id"])
        self.stdout.write(self.style.SUCCESS(
            f"{len(pending)} course CBTs {'ready to bind' if dry_run else 'bound'}; "
            f"{len(mapping) - len(pending)} already matched."
        ))
