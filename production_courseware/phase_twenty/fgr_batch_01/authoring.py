"""FGR sources for six fundraising and grants short courses."""

import importlib.util
from pathlib import Path
import re


def load(name):
    spec = importlib.util.spec_from_file_location('fgr_' + name, Path(__file__).with_name(name + '.py'))
    imported = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(imported)
    return imported


REFERENCES = load('research').REFERENCES
EVIDENCE_CHECKED_ON = '2026-11-29'
EVIDENCE_NOTE = (
    'Evidence checked 29 November 2026. Cases and figures are fictional. Source notes explain how to use '
    'open methodological research, professional guidance and contextual Nigerian scholarship. Graded ParaLearn '
    'delivery needs verified configuration and unpublished assessment items.'
)
REVIEW_REQUIREMENTS = dict(owner_material_release_authorised=True, paralearn_mixed_exam='unverified')
CASE_NOTE = ('Work from the fictional Koru Access Trust service cases. For real work, follow the organisation’s mandate, approved procedures and applicable obligations.')


def module(title, outcome, teaching, example, activity, feedback, questions):
    paragraphs = teaching.strip().split('\n\n')
    sources = sorted(set(re.findall(r'\b(?:S|R)\d+\b', teaching)))
    items = []
    for line in questions.strip().splitlines():
        point, stem, answer, a, b, c, rationale = (field.strip() for field in line.split('|'))
        items.append((point, stem, answer, [a, b, c], rationale))
    return dict(title=title, outcome=outcome, paragraphs=paragraphs, example='Fictional case: ' + example,
                activity=activity, feedback=feedback, sources=sources, items=items)


def course(number, title, cover, outcome, modules):
    return dict(
        code=f'SWP-{number:03}', title=title, slug=re.sub('[^a-z0-9]+', '-', title.lower()).strip('-'),
        cover_title=cover, school_code='FGR',
        school_name='School of Fundraising, Grants and Resource Mobilization',
        school_display='Fundraising, Grants\nand Resource Mobilization', estimated_minutes=180,
        audience='Social work learners and practitioners developing ethical fundraising, grant management and resource mobilisation skills.',
        study_guidance=CASE_NOTE + ' Complete the activity before comparing your reasoning with the feedback.',
        practice_safety_note=CASE_NOTE, outcome=outcome, modules=modules,
    )


COURSES = [load(name).build(course, module)
           for name in ('strategy', 'stewardship', 'proposals', 'compliance', 'digital', 'practicum')]
