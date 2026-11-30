"""School of Social Work in Disasters and Conflict review sources."""

import importlib.util
from pathlib import Path
import re


def load(name):
    spec = importlib.util.spec_from_file_location(f"dcs_{name}", Path(__file__).with_name(f"{name}.py"))
    source = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(source)
    return source


REFERENCES = load("research").REFERENCES
EVIDENCE_CHECKED_ON = "2026-11-30"
EVIDENCE_NOTE = ("Sources checked 30 November 2026. Kalo River District, Nadi and Lemara are fictional. "
                 "Apply standards with current local protocols, verified services and competent supervision.")
REVIEW_REQUIREMENTS = dict(paralearn_mixed_exam="unverified")
CASE_NOTE = ("Use fictional records only. Use competent local routes for urgent protection, clinical and technical issues. "
             "Practise referral and dialogue in supervised simulation.")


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
                cover_title=cover, school_code="DCS",
                school_name="School of Social Work in Disasters and Conflict",
                school_display="Social Work in\nDisasters and Conflict",
                estimated_minutes=180,
                audience="Social work learners, community practitioners and recovery staff supporting people affected by disasters, displacement or conflict.",
                study_guidance=CASE_NOTE + " Complete each practice exercise before reading the feedback.",
                practice_safety_note=CASE_NOTE, outcome=outcome, modules=modules)


COURSES = [load(name).build(course, module) for name in (
    "conflict_analysis", "displacement", "dialogue", "trauma_support", "recovery", "practicum",
)]
