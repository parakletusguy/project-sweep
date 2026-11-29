"""Build the draft ParaLearn blueprint and VTS curriculum map."""

import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from schools.exam_blueprints import validate_blueprint

BATCH = ROOT / 'production_courseware/phase_twenty_two/vts_batch_01'
CODES = [f'SWP-{n:03}' for n in range(133, 139)]
COVERAGE = {
    'SWP-133': (2, 3, 2),
    'SWP-134': (2, 3, 2),
    'SWP-135': (2, 2, 2),
    'SWP-136': (3, 2, 2),
    'SWP-137': (2, 3, 2),
    'SWP-138': (2, 2, 2),
}
PRIVATE = ROOT / 'production_courseware/private/phase-twenty-two'


def rubric(criteria, marks, scoring):
    return [dict(criterion=criterion, marks=marks, scoring=scoring) for criterion in criteria]


def blueprint(courses, written):
    items = []
    for course in courses:
        code = course['code']
        for module, slots in zip(course['modules'], COVERAGE[code], strict=True):
            for slot in range(1, slots + 1):
                items.append(dict(
                    id=f'VTS6-{code}-M{module["order"]}-MCQ-{slot:02}', type='MCQ',
                    marks=1, course_codes=[code], module_order=module['order'],
                    learning_outcome=module['outcome'], question_binding=None,
                ))
    for index, (code, (prompt, model, criteria)) in enumerate(zip(CODES, written["SHORT"], strict=True), 1):
        items.append(dict(
            id=f'VTS6-SA-{index:02}', type='SHORT_ANSWER', marks=5, course_codes=[code],
            prompt=prompt, model_answer=model, human_marking_required=True,
            rubric=rubric(criteria, 1, '0 missing or incorrect. 1 accurate and applied to the scenario.'),
        ))
    criteria = [*written["ESSAY_CRITERIA"], 'Prioritised decision, owners and review dates']
    essay_rubric = rubric(
        criteria, 2, '0 missing or unsafe. 1 relevant but incomplete. 2 sound applied reasoning supported by a check.',
    )
    essay_rubric.append(dict(
        criterion='Synthesise evidence into a defensible next decision', marks=1,
        scoring='0 unsupported or absent. 1 clear decision justified by the evidence and its limits.',
    ))
    for index, (prompt, model) in enumerate(written["ESSAYS"], 1):
        items.append(dict(
            id=f'VTS6-ESSAY-{index:02}', type='ESSAY', marks=15, course_codes=CODES,
            prompt=prompt, model_answer=model, rubric=essay_rubric, human_marking_required=True,
        ))
    return dict(
        status='draft_for_review', school_code='VTS', curriculum_version='VTS-proposed-six-course-0.1.0',
        provider='ParaLearn CBT', provider_assessment_id=None, provider_contract_verified=False,
        required_courses=CODES, programme_target_course_count=6, draft_catalogue_complete=True,
        curriculum_complete=False, remaining_curriculum_titles=[],
        scope_note='40 unbound MCQ slots mapped to 18 modules, one short answer per course, and two integrated essays.',
        proposed_duration_minutes=210, duration_status='Proposed pending accessibility and timing pilot.',
        marking_policy=dict(
            proposed_pass_percent=70, moderation_required=True, ai_only_finalisation=False,
            rubric_rule='Human markers record criterion scores and evidence. An independent moderator checks anchors, borderline cases and disagreements before marks are final.',
            appeals='Retain marked responses, rubric version, reasons, moderator and dated appeal or amendment records through the approved process.',
        ),
        certification=dict(authorised=False, requirements=[
            'Complete all six courses and pass the verified mixed-format ParaLearn exam.',
            'Human marking and independent moderation for written responses.',
            'Authorised signatures from Founder Prof. Mina Ogbanga and the Head of Learning. Head of Learning name and signature are pending.',
        ]),
        items=items,
    )


def main():
    package = json.loads((BATCH / 'review_package.json').read_text(encoding='utf-8'))
    courses = package['courses']
    assert [course['code'] for course in courses] == CODES
    written = json.loads((PRIVATE / 'written_items.json').read_text(encoding='utf-8'))
    exam = blueprint(courses, written)
    validation = validate_blueprint(exam)
    alignment = dict(
        school_code='VTS', evidence_checked_on=package['evidence_checked_on'],
        qualification_scope='Introductory TVET aligned to the cited standards. Academy credentials do not confer a Nigerian Skills Qualification.',
        retained_courses=[],
        courses=[dict(
            course_code=course['code'], title=course['title'],
            modules=[dict(
                order=module['order'], title=module['title'], outcome=module['outcome'],
                evidence_sources=module['sources'], practice_evidence=module['activity'],
                school_exam_mcq_slots=slots,
            ) for module, slots in zip(course['modules'], COVERAGE[course['code']], strict=True)],
        ) for course in courses],
        school_exam=validation,
    )
    blueprint_path = PRIVATE / 'school_exam_blueprint.json'
    blueprint_path.write_text(json.dumps(exam, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    specification = {
        key: exam[key] for key in (
            'status', 'school_code', 'curriculum_version', 'provider', 'provider_assessment_id',
            'provider_contract_verified', 'required_courses', 'scope_note', 'proposed_duration_minutes',
            'duration_status', 'marking_policy', 'certification',
        )
    }
    specification['sections'] = [
        {'type': 'MCQ', 'items': 40, 'marks_each': 1, 'marks': 40},
        {'type': 'SHORT_ANSWER', 'items': 6, 'marks_each': 5, 'marks': 30},
        {'type': 'ESSAY', 'items': 2, 'marks_each': 15, 'marks': 30},
    ]
    for name, data in [('school_exam_specification', specification), ('curriculum_alignment', alignment)]:
        (BATCH / f'{name}.json').write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    print(validation)


if __name__ == '__main__':
    main()
