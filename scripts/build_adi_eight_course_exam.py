"""Build the ADI coverage map and private ParaLearn blueprint."""

import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from schools.exam_blueprints import validate_blueprint

BATCH = ROOT / 'production_courseware/phase_twenty_four/adi_batch_01'
PRIVATE = ROOT / 'production_courseware/private/phase-twenty-four'
RETAINED = {
    'SWP-010': ('Aging in Place & Independent Living',
                ('Person-centred ageing', 'Home and community assessment', 'Coordinated ageing-in-place plan')),
    'SWP-011': ('Dementia Care & Caregiver Support',
                ('Understanding dementia', 'Daily support and responsive care', 'Caregiver support')),
    'SWP-012': ('Elder Abuse Prevention & Long-Term Care Advocacy',
                ('Forms and indicators of abuse', 'Safe response', 'Advocacy in long-term care')),
}


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def write(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


def course_map(package):
    courses = [
        dict(course_code=code, title=title, retained=True,
             modules=[dict(order=order, title=module, school_exam_mcq_slots=slots)
                      for order, (module, slots) in enumerate(zip(modules, [1, 2, 2], strict=True), 1)])
        for code, (title, modules) in RETAINED.items()
    ]
    for course in package['courses']:
        courses.append(dict(
            course_code=course['code'], title=course['title'], retained=False,
            modules=[dict(
                order=module['order'], title=module['title'], outcome=module['outcome'],
                evidence_sources=module['sources'], practice_evidence=module['activity'],
                school_exam_mcq_slots=slots,
            ) for module, slots in zip(course['modules'], [1, 2, 2], strict=True)],
        ))
    return courses


def blueprint(courses, written):
    codes = [course['course_code'] for course in courses]
    items = []
    for course in courses:
        code = course['course_code']
        for module in course['modules']:
            order = module['order']
            for slot in range(1, module['school_exam_mcq_slots'] + 1):
                items.append(dict(
                    id=f'ADI8-{code}-M{order}-MCQ-{slot:02}', type='MCQ', marks=1,
                    course_codes=[code], module_order=order, module_title=module['title'], question_binding=None,
                ))
    for index, (domains, prompt, model, criteria) in enumerate(written['short'], 1):
        items.append(dict(
            id=f'ADI8-SA-{index:02}', type='SHORT_ANSWER', marks=5, course_codes=domains,
            prompt=prompt, model_answer=model, human_marking_required=True,
            rubric=[dict(criterion=criterion, marks=1,
                         scoring='0 missing or incorrect. 1 correct and applied to the case.') for criterion in criteria],
        ))
    for index, (prompt, model) in enumerate(written['essays'], 1):
        weights = [2, 2, 2, 2, 1, 2, 2, 2]
        rubric = [
            dict(criterion=criterion, marks=marks, scoring=(
                '0 missing or unsafe. 1 relevant but incomplete. 2 accurate reasoning applied to the case.'
                if marks == 2 else '0 missing or unsound. 1 justified and applicable.'
            ))
            for criterion, marks in zip(written['criteria'], weights, strict=True)
        ]
        items.append(dict(
            id=f'ADI8-ESSAY-{index:02}', type='ESSAY', marks=15, course_codes=codes,
            prompt=prompt, model_answer=model, rubric=rubric, human_marking_required=True,
        ))
    return dict(
        status='draft_for_review', school_code='ADI', curriculum_version='ADI-proposed-eight-course-0.1.0',
        provider='ParaLearn CBT', provider_assessment_id=None, provider_contract_verified=False,
        required_courses=codes, programme_target_course_count=8, retained_course_domains=list(RETAINED),
        draft_catalogue_complete=True, curriculum_complete=False, remaining_curriculum_titles=[],
        scope_note='Five unbound MCQ slots per course. Six short answers cover all eight courses. Both essays integrate all eight.',
        proposed_duration_minutes=210, duration_status='Proposed pending accessibility and timing pilot.',
        marking_policy=dict(
            proposed_pass_percent=70, moderation_required=True, ai_only_finalisation=False,
            rubric_rule='Human markers record criterion scores and reasons. An independent moderator checks anchors, borderline decisions and disagreements.',
            appeals='Retain the evidence, marks, rubric version, moderation, reasons and dated appeal decisions in the approved system.',
        ),
        certification=dict(authorised=False, requirements=[
            'Complete all eight courses and pass the verified comprehensive ParaLearn exam.',
            'Human marking and independent moderation for written responses.',
            'Authorised signatures from Founder Prof. Mina Ogbanga and the Head of Learning. Head of Learning name and signature are pending.',
        ]),
        items=items,
    )


def main():
    package = read(BATCH / 'review_package.json')
    courses = course_map(package)
    assert [c['course_code'] for c in courses if not c['retained']] == [f'SWP-{n:03}' for n in range(144, 149)]
    exam = blueprint(courses, read(PRIVATE / 'written_items.json'))
    validation = validate_blueprint(exam)
    assert {code for i in exam['items'] if i['type'] == 'SHORT_ANSWER' for code in i['course_codes']} == set(exam['required_courses'])
    write(PRIVATE / 'school_exam_blueprint.json', exam)
    specification = {key: value for key, value in exam.items() if key != 'items'}
    specification['sections'] = [
        {'type': 'MCQ', 'items': 40, 'marks_each': 1, 'marks': 40},
        {'type': 'SHORT_ANSWER', 'items': 6, 'marks_each': 5, 'marks': 30},
        {'type': 'ESSAY', 'items': 2, 'marks_each': 15, 'marks': 30},
    ]
    write(BATCH / 'school_exam_specification.json', specification)
    write(BATCH / 'curriculum_alignment.json', dict(
        school_code='ADI', evidence_checked_on=package['evidence_checked_on'],
        retained_courses=list(RETAINED),
        curriculum_scope='Disability rights, accessibility and coordinated support, retaining the three gerontology courses and their prior CBT bindings.',
        courses=courses, school_exam=validation,
    ))
    print(validation)


if __name__ == '__main__':
    main()
