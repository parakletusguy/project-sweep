"""School of Social Work and Environmental Sustainability review source."""

import importlib.util
from pathlib import Path
import re


def load(name):
    spec = importlib.util.spec_from_file_location(f'sus_{name}', Path(__file__).with_name(f'{name}.py'))
    source = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(source)
    return source


REFERENCES = load('research').REFERENCES
EVIDENCE_CHECKED_ON = '2026-11-29'
EVIDENCE_NOTE = ('Sources checked 29 November 2026. The Abeni Learning Centre and its records are fictional. '
                 'Use international frameworks as benchmarks and verify applicable Nigerian requirements.')
REVIEW_REQUIREMENTS = dict(paralearn_mixed_exam='unverified')
CASE_NOTE = ('Work from the fictional Abeni Learning Centre records. Use authorised, accessible methods and '
             'refer hazardous materials and technical decisions to the responsible qualified teams.')


def module(title, outcome, teaching, example, activity, feedback, questions):
    items = []
    for line in questions.strip().splitlines():
        point, stem, answer, a, b, c, reason = (part.strip() for part in line.split('|'))
        items.append((point, stem, answer, [a, b, c], reason))
    return dict(title=title, outcome=outcome, paragraphs=teaching.strip().split('\n\n'),
                example=f'Fictional case: {example}', activity=activity, feedback=feedback,
                sources=sorted(set(re.findall(r'\b[RS]\d+\b', teaching))), items=items)


def course(number, title, cover, outcome, modules):
    return dict(code=f'SWP-{number:03}', title=title,
                slug=re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-'),
                cover_title=cover, school_code='SUS',
                school_name='School of Social Work and Environmental Sustainability',
                school_display='Social Work and\nEnvironmental Sustainability',
                estimated_minutes=180,
                audience='Social work learners, community practitioners and staff who plan or review institutional sustainability initiatives.',
                study_guidance=CASE_NOTE + ' Complete each case exercise before reading the feedback.',
                practice_safety_note=CASE_NOTE, outcome=outcome, modules=modules)


COURSES = [load(name).build(course, module) for name in (
    'systems', 'operations', 'circular', 'education', 'reporting', 'practicum',
)]
