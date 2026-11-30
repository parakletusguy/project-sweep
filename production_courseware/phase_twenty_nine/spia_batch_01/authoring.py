"""School of Social Work and the Petroleum Industry Act review sources."""

import importlib.util
from pathlib import Path
import re


def load(name):
    spec = importlib.util.spec_from_file_location(f"spia_{name}", Path(__file__).with_name(f"{name}.py"))
    source = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(source)
    return source


REFERENCES = load("research").REFERENCES
EVIDENCE_CHECKED_ON = "2026-11-30"
EVIDENCE_NOTE = ("Sources checked 30 November 2026. Orumi Creek and its records are fictional. "
                 "The legal examples concern upstream host communities. Verify current instruments and authority before practice.")
REVIEW_REQUIREMENTS = dict(paralearn_mixed_exam="unverified")
CASE_NOTE = ("Use fictional Orumi Creek records. Refer statutory decisions, financial approvals, urgent hazards and disputes "
             "through the authorised trust, regulator or qualified service.")


def module(title, outcome, teaching, example, activity, feedback, questions):
    items = []
    for line in questions.strip().splitlines():
        point, stem, answer, a, b, c, reason = (part.strip() for part in line.split("|"))
        items.append((point, stem, answer, [a, b, c], reason))
    return dict(title=title, outcome=outcome, paragraphs=teaching.strip().split("\n\n"),
                example=f"Fictional case: {example}", activity=activity, feedback=feedback,
                sources=sorted(set(re.findall(r"\b[RS]\d+\b", teaching))), items=items)


def course(number, title, cover, outcome, modules):
    return dict(code=f"SWP-{number:03}", title=title,
                slug=re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-"),
                cover_title=cover, school_code="SPIA",
                school_name="School of Social Work and the Petroleum Industry Act",
                school_display="Social Work and the\nPetroleum Industry Act",
                estimated_minutes=180,
                audience="Social work learners, community facilitators and development planning staff in upstream petroleum host communities.",
                study_guidance=CASE_NOTE + " Complete each practice exercise before reading the feedback.",
                practice_safety_note=CASE_NOTE, outcome=outcome, modules=modules)


COURSES = [load(name).build(course, module) for name in (
    "boundaries", "governance", "assessment", "budgets", "grievance", "practicum",
)]
