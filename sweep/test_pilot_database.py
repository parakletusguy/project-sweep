import os
from pathlib import Path
from runpy import run_path
from unittest.mock import patch

from django.core.exceptions import ImproperlyConfigured
from django.test import SimpleTestCase

from sweep.pilot_database import PRODUCTION_PROJECT_REF


class PilotDatabaseStartupTests(SimpleTestCase):
    project_ref = "stagingprojectref123"
    direct_database = f"postgresql://postgres:example@db.{project_ref}.supabase.co:5432/postgres"
    pooler = "aws-0-eu-west-1.pooler.supabase.com"

    def load_settings(self, **overrides):
        environment = {"PYTHON_DOTENV_DISABLED": "1", **overrides}
        with patch.dict(os.environ, environment, clear=True):
            return run_path(str(Path(__file__).with_name("settings.py")))

    def load_pilot_settings(self, **overrides):
        environment = {
            "SWEEP_DCS_PILOT_PROJECT_REF": self.project_ref,
            "SUPABASE_URL": f"https://{self.project_ref}.supabase.co",
            "PARALEARN_PILOT_WEBHOOK_LEARNERS": "synthetic-learner",
            **overrides,
        }
        return self.load_settings(**environment)

    def test_pilot_loads_with_matching_direct_and_pooled_databases(self):
        pooled = f"postgresql://postgres.{self.project_ref}:example@{self.pooler}:6543/postgres"
        for database_url in (self.direct_database, pooled):
            with self.subTest(database_url=database_url):
                settings = self.load_pilot_settings(DATABASE_URL=database_url)
                self.assertEqual(settings["SWEEP_DCS_PILOT_PROJECT_REF"], self.project_ref)

    def test_pilot_rejects_missing_or_production_project_reference(self):
        for project_ref in ("", PRODUCTION_PROJECT_REF):
            with self.subTest(project_ref=project_ref), self.assertRaisesMessage(
                ImproperlyConfigured, "requires a non-production Supabase project reference"
            ):
                self.load_pilot_settings(SWEEP_DCS_PILOT_PROJECT_REF=project_ref)

    def test_pilot_does_not_fall_back_to_sqlite_or_a_different_supabase_project(self):
        production = f"postgresql://postgres:example@db.{PRODUCTION_PROJECT_REF}.supabase.co:5432/postgres"
        other_tenant = f"postgresql://postgres.{PRODUCTION_PROJECT_REF}:example@{self.pooler}:6543/postgres"
        for database_url in ("", production, other_tenant):
            with self.subTest(database_url=database_url), self.assertRaisesMessage(
                ImproperlyConfigured, "DATABASE_URL must use its configured staging project"
            ):
                self.load_pilot_settings(DATABASE_URL=database_url)

    def test_pilot_rejects_storage_from_another_project(self):
        with self.assertRaisesMessage(ImproperlyConfigured, "SUPABASE_URL must use the same staging project"):
            self.load_pilot_settings(
                DATABASE_URL=self.direct_database,
                SUPABASE_URL=f"https://{PRODUCTION_PROJECT_REF}.supabase.co",
            )

    def test_shared_relay_uses_its_existing_database_without_pilot_receiver_settings(self):
        production = f"postgresql://postgres:example@db.{PRODUCTION_PROJECT_REF}.supabase.co:5432/postgres"
        relay_url = "https://sweep-test.vercel.app/courses/paralearn/webhook/"
        settings = self.load_settings(DATABASE_URL=production, PARALEARN_PILOT_WEBHOOK_URL=relay_url)
        self.assertEqual(settings["PARALEARN_PILOT_WEBHOOK_URL"], relay_url)
        with self.assertRaisesMessage(ImproperlyConfigured, "receiver and the shared webhook relay separately"):
            self.load_pilot_settings(DATABASE_URL=self.direct_database, PARALEARN_PILOT_WEBHOOK_URL=relay_url)
