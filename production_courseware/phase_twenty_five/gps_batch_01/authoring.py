"""Six courses in global social work partnerships and professional standards."""
import importlib.util
from pathlib import Path
import re


def load(name):
    spec = importlib.util.spec_from_file_location(f'gps_{name}', Path(__file__).with_name(f'{name}.py'))
    source = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(source)
    return source


REFERENCES = load('research').REFERENCES
EVIDENCE_CHECKED_ON = '2026-11-29'
EVIDENCE_NOTE = ('Sources checked 29 November 2026. International frameworks are practice benchmarks. '
                 'Confirm applicable local law and professional authority. All Bay Reach cases are fictional.')
REVIEW_REQUIREMENTS = dict(paralearn_mixed_exam='unverified')
CASE_NOTE = ('Use fictional Bay Reach records. Verify professional scope and the appropriate safeguarding, '
             'privacy and approval routes with the responsible organisations in actual practice.')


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
                cover_title=cover, school_code='GPS',
                school_name='School of Global Partnerships, Ethics and Professional Standards',
                school_display='Global Partnerships, Ethics\nand Professional Standards',
                estimated_minutes=180,
                audience='Social work learners, supervisors and programme staff collaborating across institutions and jurisdictions.',
                study_guidance=CASE_NOTE + ' Complete each case exercise before reading the feedback.',
                practice_safety_note=CASE_NOTE, outcome=outcome, modules=modules)


COURSES = [load(name).build(course, module) for name in (
    'ethics', 'localization', 'intercultural', 'governance', 'quality', 'practicum',
)]
