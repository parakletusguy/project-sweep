"""Build the draft mixed ParaLearn school exam for all eight LMI courses."""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from schools.exam_blueprints import validate_blueprint

BATCH = ROOT / 'production_courseware/phase_nineteen/lmi_batch_01'
RETAINED = {'SWP-033': 'Leadership Supervision and Programme Management'}
CODES = [*RETAINED, *(f'SWP-{number:03}' for number in range(116, 123))]

SHORT = [
    (('SWP-033', 'SWP-117'), 'Late-shift workers repeatedly skip supervision as demand increases. Give five steps a programme lead should take to restore safe team practice.',
     'Test demand and coverage, provide protected supervision, clarify referral roles, offer safe escalation and assign a verification date.',
     ['Workload evidence', 'Protected supervision', 'Role clarity', 'Escalation', 'Review']),
    (('SWP-116',), 'Two service options compete for one interpreter. One option has an untested confidential booking route. Give five elements of the strategy decision.',
     'Define the mission outcome, assess exclusion, compare capacity and full costs, treat privacy as a prerequisite and set an authorised review.',
     ['Outcome', 'Equity', 'Capacity and cost', 'Safeguard', 'Decision and review']),
    (('SWP-118',), 'Unrestricted cash is NGN 120,000. Unrestricted commitments due this week are NGN 150,000 and a receipt arrives next week. There is a separate restricted transport grant. Describe the gap and give four control or response steps.',
     'Report a NGN 30,000 timing gap, verify usable balances and dates, respect funding restrictions, escalate for an authorised service and cash plan, and review subsequent reconciliation.',
     ['Correct gap', 'Verification', 'Restrictions', 'Authorised response', 'Reconciliation']),
    (('SWP-119',), 'A trustee has a direct interest in a supplier, and the proposed contract exceeds management’s delegation. Specify five actions required for a defensible decision.',
     'Declare the interest, apply the approved conflict process, check voting and quorum, route the proposal to the authorised body and record the evidence and decision.',
     ['Declaration', 'Conflict management', 'Quorum', 'Authority', 'Records']),
    (('SWP-120',), 'A one-week procedure improves acknowledgement but increases next-shift backlog. Give five elements of the next improvement cycle.',
     'Clarify the prediction, compare process and outcome, investigate shifted burden, adapt and test within safe limits, and assign a review trigger and owner.',
     ['Prediction', 'Two distinct measures', 'Balancing measure', 'Adapted test', 'Review and authority']),
    (('SWP-121', 'SWP-122'), 'A community partner exits in a month and the proposed successor has offered a contact number only. Give five safeguards for a verified continuity decision.',
     'Confirm authority and delivery capacity, agree responsibilities and resources, protect information, test an urgent referral and retain an authorised fallback and review.',
     ['Authority and capacity', 'Agreement', 'Safe transfer', 'Test', 'Fallback and follow-up']),
]
ESSAYS = [
    ('Aro Bridge has uncertain unrestricted cash, overloaded staff and an exiting referral partner. Trustees want to expand service hours. Apply all eight LMI courses to defend a phased decision and clear conditions for expansion.',
     'Show reflective supervision and role clarity. Define the strategic choice and equity. Address workload and competence. Calculate feasible cash and controls. Route decisions and conflicts correctly. Specify readiness and tests. Verify partner mandate, capacity and continuity. Integrate measures, fallback and handover in a defensible plan.'),
    ('An expansion report treats acknowledgement as completed advice. The next shift reports overload, an approval conflict has emerged, and a successor’s capacity is unverified. Use all eight LMI courses to critique the report and design a corrective plan.',
     'Re-establish the service aim and examine supervision. Review strategic trade-offs and access. Restore worker safeguards and capacity. Verify finance and payment evidence. Manage the conflict through authorised governance. Redesign tests and balancing measures. Confirm partner roles and protections. Make a reviewable adopt, adapt or pause decision and plan the handover.'),
]


def rubric(criteria, marks, scoring):
    return [dict(criterion=criterion, marks=marks, scoring=scoring) for criterion in criteria]


def blueprint():
    items = [
        dict(id=f'LMI8-{code}-MCQ-{slot:02}', type='MCQ', marks=1, course_codes=[code], question_binding=None)
        for code in CODES for slot in range(1, 6)
    ]
    for index, (codes, prompt, model, criteria) in enumerate(SHORT, 1):
        items.append(dict(id=f'LMI8-SA-{index:02}', type='SHORT_ANSWER', marks=5,
                          course_codes=list(codes), prompt=prompt, model_answer=model,
                          human_marking_required=True,
                          rubric=rubric(criteria, 1, '0 missing or unsound. 1 accurate reasoning applied to the case.')))
    criteria = [
        'Accountable leadership and strategy (033 and 116)',
        'Work design, supervision and change testing (117 and 120)',
        'Financial controls, lawful governance and oversight (118 and 119)',
        'Equitable partnership and verified transition (121)',
        'Integrated and defensible institutional improvement plan (122)',
    ]
    scoring = '0 missing or unsafe. 1 limited relevant point. 2 sound reasoning with a gap. 3 coherent applied reasoning with a verifiable action.'
    for index, (prompt, model) in enumerate(ESSAYS, 1):
        items.append(dict(id=f'LMI8-ESSAY-{index:02}', type='ESSAY', marks=15, course_codes=CODES,
                          prompt=prompt, model_answer=model, human_marking_required=True,
                          rubric=rubric(criteria, 3, scoring)))
    return dict(
        status='draft_for_review', school_code='LMI', curriculum_version='LMI-proposed-eight-course-0.1.0',
        provider='ParaLearn CBT', provider_assessment_id=None, provider_contract_verified=False,
        required_courses=CODES, programme_target_course_count=8, draft_catalogue_complete=True,
        curriculum_complete=False, remaining_curriculum_titles=[], retained_course_domains=RETAINED,
        scope_note='Five MCQ slots per course. Six short answers collectively cover all eight courses. Both essays span all eight.',
        proposed_duration_minutes=210, duration_status='Proposed timing for learner and accessibility piloting.',
        marking_policy=dict(proposed_pass_percent=70, moderation_required=True, ai_only_finalisation=False,
                            rubric_rule='Record human criterion scores, reasons, rubric version and the independent moderator.',
                            appeals='Retain responses, criteria, reasons, moderation and dated appeal and amendment outcomes.'),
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
