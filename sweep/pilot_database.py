"""Identify the approved Supabase target for the isolated DCS pilot."""

import re

from django.core.exceptions import ImproperlyConfigured


PRODUCTION_PROJECT_REF = "zuieopythyjvupcxyjng"


def require_isolated_pilot_database(config, project_ref):
    if not re.fullmatch(r"[a-z0-9]{20}", project_ref or "") or project_ref == PRODUCTION_PROJECT_REF:
        raise ImproperlyConfigured("The DCS pilot requires a non-production Supabase project reference.")

    host = config.get("HOST", "")
    direct = host == f"db.{project_ref}.supabase.co"
    pooled = host.endswith(".pooler.supabase.com") and config.get("USER", "").endswith(f".{project_ref}")
    if config.get("ENGINE") != "django.db.backends.postgresql" or not (direct or pooled):
        raise ImproperlyConfigured("The DCS pilot DATABASE_URL must use its configured staging project.")


def require_isolated_pilot_storage(url, project_ref):
    if url.rstrip("/") != f"https://{project_ref}.supabase.co":
        raise ImproperlyConfigured("The DCS pilot SUPABASE_URL must use the same staging project as DATABASE_URL.")
