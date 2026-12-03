import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from django.core.management import call_command, CommandError
from django.test import TestCase

from schools.models import School
from .models import Course


class CourseCbtBindingTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        school = School.objects.create(name="CBT binding test")
        cls.legacy = Course.objects.create(
            school=school, title="Legacy", course_code="SWP-001", paralearn_assessment_id="exam_legacy",
        )
        cls.new = Course.objects.create(school=school, title="New", course_code="SWP-035")

    def bind(self, mapping, **options):
        output = io.StringIO()
        with TemporaryDirectory() as folder:
            name = Path(folder) / "mapping.json"
            name.write_text(json.dumps(mapping), encoding="utf-8")
            call_command("map_paralearn_assessments", from_json=name, preserve_existing=True,
                         stdout=output, **options)
        return output.getvalue()

    def test_dry_run_then_apply_is_safe_to_retry(self):
        mapping = {"SWP-035": "exam_new"}
        self.assertIn("ready to bind", self.bind(mapping, dry_run=True))
        self.new.refresh_from_db()
        self.assertEqual(self.new.paralearn_assessment_id, "")
        self.assertIn("1 course CBTs bound", self.bind(mapping))
        self.assertIn("1 already matched", self.bind(mapping))
        self.new.refresh_from_db()
        self.legacy.refresh_from_db()
        self.assertEqual(self.new.paralearn_assessment_id, "exam_new")
        self.assertEqual(self.legacy.paralearn_assessment_id, "exam_legacy")

    def test_overwrite_or_reused_exam_rejects_the_batch(self):
        with self.assertRaisesMessage(CommandError, "overwrite"):
            self.bind({"SWP-035": "exam_new", "SWP-001": "exam_wrong"})
        with self.assertRaisesMessage(CommandError, "already bound"):
            self.bind({"SWP-035": "exam_legacy"})
        self.new.refresh_from_db()
        self.legacy.refresh_from_db()
        self.assertEqual(self.new.paralearn_assessment_id, "")
        self.assertEqual(self.legacy.paralearn_assessment_id, "exam_legacy")

    def test_missing_or_inactive_course_rejects_the_batch(self):
        with self.assertRaisesMessage(CommandError, "missing"):
            self.bind({"SWP-035": "exam_new", "SWP-184": "exam_other"})
        Course.objects.filter(pk=self.new.pk).update(is_active=False)
        with self.assertRaisesMessage(CommandError, "expected one active course"):
            self.bind({"SWP-035": "exam_new"})
        self.new.refresh_from_db()
        self.assertEqual(self.new.paralearn_assessment_id, "")
