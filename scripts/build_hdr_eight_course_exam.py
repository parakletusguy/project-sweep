"""Build the mixed ParaLearn exam blueprint for all eight HDR courses."""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from schools.exam_blueprints import validate_blueprint

BATCH = ROOT / 'production_courseware/phase_seventeen/hdr_batch_01'
RETAINED = {
    'SWP-025': 'Disaster Preparedness & Response Planning',
    'SWP-026': 'Psychological First Aid',
    'SWP-027': 'Long-Term Disaster Recovery Support',
}
CODES = [*RETAINED, *(f'SWP-{n:03}' for n in range(105, 110))]

SHORT = [
    (('SWP-025', 'SWP-105'), 'After fictional flood alerts an operator offers vehicles for a favoured ward. Give five entries in a first-period activation and allocation decision.',
     'Identify the relevant plan and roles, set the decision window, prioritise need and urgency, protect independence from the restriction, and specify recheck and feedback.',
     ['Activation and roles', 'Time window', 'Impartiality', 'Independence', 'Review and accountability']),
    (('SWP-026', 'SWP-107'), 'A resident asks for practical help and privately reports misconduct by an aid worker. Give five safe first-response steps.',
     'Listen without pressing for detail, check immediate safety, explain options and confidentiality limits, use designated reporting and consent-aware support paths, and agree secure follow-up.',
     ['Supportive contact', 'Immediate safety', 'Options and limits', 'Appropriate paths', 'Follow-up']),
    (('SWP-027',), 'Six weeks later, temporary outreach is ending and households face continuing transport and income barriers. Give five steps for a recovery plan.',
     'Elicit household goals, assess sustained disability and cost barriers, agree local roles and service handoff, establish usable measures and a baseline, and set an adjustment and review date.',
     ['Recovery goals', 'Barriers', 'Service continuity', 'Outcome evidence', 'Review']),
    (('SWP-106',), 'A relief-centre survey finds that twenty of forty respondents cannot access transport. Two settlements have not been reached. Write five elements of the rapid assessment brief.',
     'Scope the conclusion to respondents, state unassessed areas, compare record sources, plan accessible enquiry with omitted groups, and specify an interim decision and review trigger.',
     ['Frame and denominator', 'Coverage limits', 'Sources', 'Inclusion', 'Decision and recheck']),
    (('SWP-108',), 'Eighteen referrals are sent, fifteen acknowledged and ten reach a service that closes tomorrow. Specify five items in the coordination plan.',
     'Distinguish referral stages, confirm successor capacity and mandate, protect referral information, choose an accessible fallback, and verify continued use with a named owner.',
     ['Correct stages', 'Confirmed capacity', 'Protection', 'Fallback', 'Follow-through']),
    (('SWP-109',), 'Eight of ten routine tabletop tests succeed. Both low-access tests fail and a simulated confidential report reaches the wrong queue. Give five entries in the debrief.',
     'Preserve both rates, name the access failure, correct the protected handoff, assign repeat tests under comparable conditions, and record the decision and accountability date.',
     ['Comparable denominators', 'Inclusion failure', 'Protection correction', 'Retest', 'Decision and owner']),
]
ESSAYS = [
    ('Design a phased Okele Reach flood response. One ward is hard to reach, a donor asks for preferential treatment, a worker receives a private safeguarding concern, and the temporary referral desk will close. Use all eight HDR courses to explain what can proceed and what requires a further check.',
     'Apply activation roles and boundaries. Provide supportive first contact and timely practical linkage. Identify longer-term service and livelihood needs. Use humanitarian principles and quality measures. Scope assessment evidence and accessibility. Protect reporting and consent-aware support. Verify capacity and transition. Rehearse failure cases and defend a conditional decision.'),
    ('Critique a fictional response completion report. Its shelter survey is described as representative, messages count as services received, referral acknowledgements count as outcomes, and the public dashboard includes identifiable concerns. Dispersed households and recovery agencies dispute the conclusion. Apply all eight courses to revise the plan and monitoring.',
     'Compare preparedness actions with the operating record. Explain appropriate supportive contact. Define sustained recovery outcomes. Apply the quality and accountability commitments. Correct sampling and accessibility limits. Protect case information and route safeguarding appropriately. Reconcile capacity, referral stages and continuity. Retest exceptions and set a review threshold and owner.'),
]


def rubric(criteria, marks, scoring):
    return [dict(criterion=criterion, marks=marks, scoring=scoring) for criterion in criteria]


def blueprint():
    items = [
        dict(id=f'HDR8-{code}-MCQ-{slot:02}', type='MCQ', marks=1, course_codes=[code], question_binding=None)
        for code in CODES for slot in range(1, 6)
    ]
    for index, (codes, prompt, model, criteria) in enumerate(SHORT, 1):
        items.append(dict(id=f'HDR8-SA-{index:02}', type='SHORT_ANSWER', marks=5,
                          course_codes=list(codes), prompt=prompt, model_answer=model,
                          human_marking_required=True,
                          rubric=rubric(criteria, 1, '0 missing or unsound. 1 accurate reasoning applied to the case.')))
    criteria = [
        'Preparedness activation and principled quality decision (025 and 105)',
        'Appropriate first contact and protected safeguarding (026 and 107)',
        'Recovery goals and verified service transition (027 and 108)',
        'Bounded evidence and inclusive rapid assessment (106)',
        'Demonstrable action, corrected failures and sustainable review (109)',
    ]
    scoring = '0 missing or unsafe. 1 limited relevant point. 2 sound reasoning with a gap. 3 coherent applied reasoning with accountable next action.'
    for index, (prompt, model) in enumerate(ESSAYS, 1):
        items.append(dict(id=f'HDR8-ESSAY-{index:02}', type='ESSAY', marks=15, course_codes=CODES,
                          prompt=prompt, model_answer=model, human_marking_required=True,
                          rubric=rubric(criteria, 3, scoring)))
    return dict(
        status='draft_for_review', school_code='HDR', curriculum_version='HDR-proposed-eight-course-0.1.0',
        provider='ParaLearn CBT', provider_assessment_id=None, provider_contract_verified=False,
        required_courses=CODES, programme_target_course_count=8, draft_catalogue_complete=True,
        curriculum_complete=False, remaining_curriculum_titles=[], retained_course_domains=RETAINED,
        scope_note='Five MCQ slots per course. Six short answers collectively cover all eight courses. Both essays integrate all eight.',
        proposed_duration_minutes=210, duration_status='Proposed timing for learner and accessibility piloting.',
        marking_policy=dict(
            proposed_pass_percent=70, moderation_required=True, ai_only_finalisation=False,
            rubric_rule='Record human criterion scores, reasons, rubric version and the independent moderator.',
            appeals='Retain responses, criteria, reasons, moderation and dated appeal and amendment outcomes.',
        ),
        certification=dict(authorised=False, requirements=[
            'Complete every approved course and pass the final verified mixed ParaLearn exam.',
            'Human marking and independent moderation for written responses.',
            'Authorised signatures from the Head of Learning and Founder Prof. Mina Ogbanga.',
        ]),
        items=items,
    )


if __name__ == '__main__':
    data = blueprint()
    print(validate_blueprint(data))
    (BATCH / 'school_exam_blueprint.json').write_text(json.dumps(data, indent=2) + '\n', encoding='utf-8')
