"""Five additions for the Youth Development and Employability school."""

import importlib.util
from pathlib import Path
import re


def load(name):
    spec = importlib.util.spec_from_file_location(f'yde_{name}', Path(__file__).with_name(f'{name}.py'))
    source = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(source)
    return source


REFERENCES = load('research').REFERENCES
EVIDENCE_CHECKED_ON = '2026-11-29'
EVIDENCE_NOTE = (
    'Sources checked 29 November 2026. Frameworks support programme design. Regional and global findings '
    'guide questions for local validation. A Nigerian descriptive survey gives local context. All teaching cases and figures are fictional.'
)
REVIEW_REQUIREMENTS = dict(paralearn_mixed_exam='unverified')
CASE_NOTE = (
    'Use fictional Omi Junction records. For actual youth work, follow the applicable safeguarding, '
    'accessibility and privacy procedures. Confirm the responsible local referral role before using any route.'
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
        cover_title=cover, school_code='YDE', school_name='School of Youth Development and Employability',
        school_display='Youth Development\nand Employability', estimated_minutes=180,
        audience='Youth workers, school support staff and programme facilitators helping young people navigate education and work transitions.',
        study_guidance=CASE_NOTE + ' Complete each practice task before reading the feedback.',
        practice_safety_note=CASE_NOTE, outcome=outcome, modules=modules,
    )


COURSES = [load(name).build(course, module) for name in (
    'participation', 'career', 'livelihoods', 'mentoring', 'practicum',
)]
