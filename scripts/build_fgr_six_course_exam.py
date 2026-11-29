"""Build the draft mixed ParaLearn school exam for all six FGR courses."""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from schools.exam_blueprints import validate_blueprint

BATCH = ROOT / 'production_courseware/phase_twenty/fgr_batch_01'
CODES = [f'SWP-{number:03}' for number in range(123, 129)]
MCQ_SLOTS = [7, 6, 7, 7, 6, 7]

SHORT = [
    ('A funder offers money for transport if named households are publicised and selected by the donor. Give five elements of the gift decision.',
     'Check mission, safeguard dignity and privacy, preserve fair eligibility, verify authority and document revised terms or a decline.',
     ['Mission fit', 'Safeguarding', 'Eligibility', 'Authority', 'Decision record']),
    ('A prior cohort of 75 donors includes 45 returning donors this year. One donor wants a private receipt and no appeal messages. Calculate retention and give four stewardship actions.',
     'Report 60 percent with the relevant denominator, send the requested receipt, protect the donor’s recognition choice, apply the outreach preference and verify the update.',
     ['Retention', 'Receipt', 'Recognition', 'Preference', 'Verification']),
    ('A proposal has NGN 850,000 in eligible costs and NGN 150,000 in confirmed eligible support. Calculate the request, distinguish output and outcome, and give two cross-checks.',
     'Request NGN 700,000. Define delivery as an output and timely advice as an outcome. Check eligible grant terms and match costed volume with the work plan.',
     ['Request', 'Output', 'Outcome', 'Award conditions', 'Reconciliation']),
    ('Verified records show 25 of 100 shared hours benefit an award. An approved hours-based rule applies, but the full cost was claimed. Give five elements of the correction.',
     'Identify the supported 25 percent. Document the evidence and exception, escalate, correct under the award and independently retest subsequent claims.',
     ['Allocation', 'Evidence', 'Escalation', 'Correction', 'Control test']),
    ('An appeal has 300 eligible unique visitors, 30 cleared donors and a photograph that could identify a child. Calculate conversion and give four responsible next steps.',
     'Report 10 percent. Withhold the risky story, review indirect identifiers and best interests, choose an accurate alternative and verify accessibility and approval.',
     ['Conversion', 'Withhold', 'Risk review', 'Safer format', 'Approval and access']),
    ('A partner contribution will arrive after the first proposal commitments fall due. Give five elements of a revised and defensible bid.',
     'Update cash dates, review award and restrictions, protect open services, compare a safe reduced-scope or bridged option, and reconcile final documents and authorisations.',
     ['Cash timing', 'Conditions', 'Continuity', 'Options', 'Reconciled proposal']),
]
ESSAYS = [
    ('Koru Access Trust seeks a transport grant and flexible appeal income. The register excludes some households, the partner requests a funded decision role, and a donor wants personal stories. Use all six FGR courses to defend a viable funding proposal.',
     'Define a mission-aligned mix and gift conditions. Verify prospects and preferences. Build a bounded need, theory, outcome and budget. Specify cost and reporting checks. Use safe accurate storytelling and measures. Present a coherent bid with authority, contingency and review dates.'),
    ('A grant report overstates service completion, charges all shared costs to one award and uses a risky social media story. A donor wishes to amend the use of funds. Apply all six FGR courses to propose a transparent corrective plan.',
     'Assess mission, donor intent and approvals. Preserve donor choices. Correct the theory, terms and budget where authorised. Reconcile records and test controls. Assess the story and use a safer appeal. Integrate a feasible revision, cash and service-continuity plan with a named reviewer.'),
]


def rubric(criteria, marks, scoring):
    return [dict(criterion=criterion, marks=marks, scoring=scoring) for criterion in criteria]


def blueprint():
    items = [
        dict(id=f'FGR6-{code}-MCQ-{slot:02}', type='MCQ', marks=1, course_codes=[code], question_binding=None)
        for code, count in zip(CODES, MCQ_SLOTS) for slot in range(1, count + 1)
    ]
    for index, (code, (prompt, model, criteria)) in enumerate(zip(CODES, SHORT), 1):
        items.append(dict(id=f'FGR6-SA-{index:02}', type='SHORT_ANSWER', marks=5,
                          course_codes=[code], prompt=prompt, model_answer=model,
                          human_marking_required=True,
                          rubric=rubric(criteria, 1, '0 missing or unsound. 1 accurate reasoning applied to the case.')))
    criteria = [
        'Mission, ethics and donor relationships (123 and 124)',
        'Evidence, theory of change and defensible budget (125)',
        'Grant controls and accountable reporting (126)',
        'Accessible, accurate and responsible communications (127)',
        'Integrated proposal decision, continuity and review (128)',
    ]
    scoring = '0 missing or unsafe. 1 limited relevant point. 2 sound reasoning with a gap. 3 applied reasoning with a verifiable action.'
    for index, (prompt, model) in enumerate(ESSAYS, 1):
        items.append(dict(id=f'FGR6-ESSAY-{index:02}', type='ESSAY', marks=15, course_codes=CODES,
                          prompt=prompt, model_answer=model, human_marking_required=True,
                          rubric=rubric(criteria, 3, scoring)))
    return dict(
        status='draft_for_review', school_code='FGR', curriculum_version='FGR-proposed-six-course-0.1.0',
        provider='ParaLearn CBT', provider_assessment_id=None, provider_contract_verified=False,
        required_courses=CODES, programme_target_course_count=6, draft_catalogue_complete=True,
        curriculum_complete=False, remaining_curriculum_titles=[], retained_course_domains={},
        scope_note='Six or seven MCQ slots and one short answer per course. Both essays integrate all six courses.',
        proposed_duration_minutes=210, duration_status='Proposed timing for learner and accessibility piloting.',
        marking_policy=dict(proposed_pass_percent=70, moderation_required=True, ai_only_finalisation=False,
                            rubric_rule='Record human criterion scores, reasons, rubric version and the independent moderator.',
                            appeals='Retain responses, criteria, explanations, moderation and the dated appeal and amendment outcomes.'),
        certification=dict(authorised=False, requirements=[
            'Complete each approved course and pass the final verified mixed ParaLearn exam.',
            'Human marking and independent moderation for written responses.',
            'Authorised signatures from the Head of Learning and Founder Prof. Mina Ogbanga.',
        ]),
        items=items,
    )


if __name__ == '__main__':
    data = blueprint()
    print(validate_blueprint(data))
    (BATCH / 'school_exam_blueprint.json').write_text(json.dumps(data, indent=2) + '\n', encoding='utf-8')
