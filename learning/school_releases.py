"""Approved curriculum definitions and explicitly gated school releases."""

from dataclasses import dataclass
from functools import lru_cache
import json
from pathlib import Path
import re

from django.conf import settings

from .paralearn import launch_is_configured, webhook_is_configured


@dataclass(frozen=True)
class Curriculum:
    code: str
    version: str
    course_codes: frozenset[str]
    passing_score: int

    @property
    def exam_code(self):
        return f"SWEEP-{self.code}-FINAL"


@dataclass(frozen=True)
class SchoolRelease:
    curriculum: Curriculum
    exam_id: str
    mode: str = "closed"
    learners: frozenset[str] = frozenset()
    examiners: frozenset[str] | None = frozenset()
    moderators: frozenset[str] | None = frozenset()
    issuers: frozenset[str] | None = frozenset()
    certificate_issuance_open: bool = False


class SchoolReleaseError(ValueError):
    pass


@lru_cache(maxsize=1)
def approved_curricula():
    manifest = Path(__file__).resolve().parents[1] / "schools" / "school_final_curricula.json"
    contents = json.loads(manifest.read_text(encoding="utf-8"))
    return {
        code: Curriculum(code, row["curriculum_version"], frozenset(row["course_codes"]), row["passing_score"])
        for code, row in contents.items()
    }


def _usernames(row, field):
    values = row.get(field, [])
    if not isinstance(values, list) or any(
        not isinstance(value, str) or not value.strip() or value != value.strip() or len(value) > 150
        for value in values
    ):
        raise SchoolReleaseError(f"{field} must be a list of exact staff or learner usernames.")
    return frozenset(values)


def _unique_keys(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise SchoolReleaseError("School release configuration contains duplicate keys.")
    return result


@lru_cache(maxsize=8)
def parse_releases(raw):
    try:
        rows = json.loads(raw, object_pairs_hook=_unique_keys)
    except json.JSONDecodeError as exc:
        raise SchoolReleaseError("PARALEARN_SCHOOL_RELEASES is not a valid JSON object.") from exc
    if not isinstance(rows, dict):
        raise SchoolReleaseError("PARALEARN_SCHOOL_RELEASES must be a JSON object keyed by school code.")
    output, exam_ids = {}, set()
    curricula = approved_curricula()
    for code, row in rows.items():
        if code not in curricula or not isinstance(row, dict) or row.keys() - {
            "exam_id", "mode", "learners", "examiners", "moderators", "issuers", "certificate_issuance_open",
        }:
            raise SchoolReleaseError(f"Invalid release entry for school {code}.")
        exam_id = row.get("exam_id")
        if not isinstance(exam_id, str) or not re.fullmatch(r"exam_[A-Za-z0-9_-]{1,195}", exam_id):
            raise SchoolReleaseError(f"{code}: a ParaLearn exam ID is required.")
        if exam_id in exam_ids:
            raise SchoolReleaseError(f"{code}: the school final exam ID is already configured for another school.")
        exam_ids.add(exam_id)
        mode = row.get("mode", "closed")
        issuance = row.get("certificate_issuance_open", False)
        if mode not in ("closed", "pilot", "open") or type(issuance) is not bool:
            raise SchoolReleaseError(f"{code}: use closed, pilot or open mode and a boolean certificate setting.")
        learners, examiners, moderators, issuers = (
            _usernames(row, name) for name in ("learners", "examiners", "moderators", "issuers")
        )
        if mode == "pilot" and not learners:
            raise SchoolReleaseError(f"{code}: pilot mode requires named learners.")
        if mode != "closed" and (not examiners or not moderators or examiners & moderators):
            raise SchoolReleaseError(f"{code}: name separate examiners and moderators before opening the final.")
        if (learners & (examiners | moderators | issuers)) or (
            issuance and (mode == "closed" or not issuers)
        ):
            raise SchoolReleaseError(f"{code}: assign a permitted issuer and keep learner and staff accounts separate.")
        output[code] = SchoolRelease(
            curriculum=curricula[code], exam_id=exam_id, mode=mode, learners=learners,
            examiners=examiners, moderators=moderators, issuers=issuers, certificate_issuance_open=issuance,
        )
    return output


def configured_releases():
    raw = settings.PARALEARN_SCHOOL_RELEASES
    if raw:
        return parse_releases(raw)
    # The original DCS pilot settings remain usable for existing deployments.
    exam_id = settings.PARALEARN_DCS_PILOT_EXAM_ID
    if not exam_id:
        return {}
    return {"DCS": SchoolRelease(
        approved_curricula()["DCS"], exam_id, "pilot",
        learners=settings.PARALEARN_DCS_PILOT_LEARNERS,
        examiners=None, moderators=None, issuers=None,
        certificate_issuance_open=settings.SWEEP_DCS_CERTIFICATE_ISSUANCE_OPEN,
    )}


def release_for(code):
    if not code:
        return None
    try:
        return configured_releases().get(code)
    except SchoolReleaseError:
        # A bad deployment value must never open an exam or fall back to a pilot.
        return None


def transport_ready():
    return launch_is_configured() and webhook_is_configured()


def access_for(user, school):
    if not (user.is_authenticated and user.is_active and school.is_active and not school.is_historical
            and transport_ready()):
        return None
    release = release_for(school.code)
    if release and (
        release.mode == "open" or release.mode == "pilot" and user.get_username() in release.learners
    ):
        return release
    return None


def reviewer_allowed(release, user, kind):
    """Existing legacy settings rely on Django permissions; named releases scope them by school."""
    if release is None:
        return False
    allowed = getattr(release, kind)
    return allowed is None or user.get_username() in allowed
