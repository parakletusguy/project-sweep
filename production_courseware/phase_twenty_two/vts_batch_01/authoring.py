"""Vocational and Technical Skills for Livelihoods course package."""

import importlib.util
from pathlib import Path
import re


def load(name):
    spec = importlib.util.spec_from_file_location(f'vts_{name}', Path(__file__).with_name(f'{name}.py'))
    source = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(source)
    return source


REFERENCES = load('research').REFERENCES
EVIDENCE_CHECKED_ON = '2026-11-29'
EVIDENCE_NOTE = (
    'Sources checked 29 November 2026. The curriculum uses Nigerian occupational standards as references '
    'for planning and evidence. Trade qualifications and recognition of prior learning depend on the authorised '
    'provider, standard and awarding body. All practice cases and figures are fictional.'
)
REVIEW_REQUIREMENTS = dict(paralearn_mixed_exam='unverified')
CASE_NOTE = (
    'Use only fictional records and low-risk, supervised simulations. '
    'Actual work requires local safety checks, authorisation and competent supervision.'
)


def module(title, outcome, teaching, example, activity, feedback, questions):
    items = []
    for line in questions.strip().splitlines():
        point, stem, answer, a, b, c, rationale = (field.strip() for field in line.split('|'))
        items.append((point, stem, answer, [a, b, c], rationale))
    return dict(
        title=title, outcome=outcome, paragraphs=teaching.strip().split('\n\n'),
        example=f'Fictional case: {example}', activity=activity, feedback=feedback,
        sources=sorted(set(re.findall(r'\b[RS]\d+\b', teaching))), items=items,
    )


def course(number, title, cover, outcome, modules):
    return dict(
        code=f'SWP-{number:03}', title=title,
        slug=re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-'),
        cover_title=cover, school_code='VTS',
        school_name='School of Vocational and Technical Skills for Livelihoods',
        school_display='Vocational and Technical\nSkills for Livelihoods',
        estimated_minutes=180,
        audience='Adult learners preparing for vocational training, supported work placements or livelihood transitions in Nigeria.',
        study_guidance=CASE_NOTE + ' Complete each practice task before reading the feedback.',
        practice_safety_note=CASE_NOTE, outcome=outcome, modules=modules,
    )


COURSES = [load(name).build(course, module) for name in (
    'pathway', 'digital', 'green', 'safety', 'apprenticeship', 'portfolio',
)]
