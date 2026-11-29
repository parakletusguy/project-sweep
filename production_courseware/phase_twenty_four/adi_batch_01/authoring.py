"""Five additions for Aging, Disability and Inclusive Services."""

import importlib.util
from pathlib import Path
import re


def load(name):
    spec = importlib.util.spec_from_file_location(f'adi_{name}', Path(__file__).with_name(f'{name}.py'))
    source = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(source)
    return source


REFERENCES = load('research').REFERENCES
EVIDENCE_CHECKED_ON = '2026-11-29'
EVIDENCE_NOTE = (
    'Sources checked 29 November 2026. International frameworks inform service design. Verify Nigerian '
    'legal and local referral routes for actual cases. Nigerian studies inform local inquiry and do not establish '
    'outcomes for a particular service. All teaching cases and figures are fictional.'
)
REVIEW_REQUIREMENTS = dict(paralearn_mixed_exam='unverified')
CASE_NOTE = (
    'Use fictional Ajala Ward records. In practice follow approved accessibility, consent, safeguarding and '
    'referral procedures. Refer clinical decisions and assistive product fitting to qualified personnel.'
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
        cover_title=cover, school_code='ADI', school_name='School of Aging, Disability and Inclusive Services',
        school_display='Aging, Disability and\nInclusive Services', estimated_minutes=180,
        audience='Social work learners, community practitioners and service coordinators working with older adults, disabled people and caregivers.',
        study_guidance=CASE_NOTE + ' Complete each practice task before reading the feedback.',
        practice_safety_note=CASE_NOTE, outcome=outcome, modules=modules,
    )


COURSES = [load(name).build(course, module) for name in (
    'rights', 'access', 'coordination', 'caregivers', 'practicum',
)]
