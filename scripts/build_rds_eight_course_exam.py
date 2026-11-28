"""Build the draft mixed ParaLearn exam for all eight RDS courses."""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from schools.exam_blueprints import validate_blueprint

BATCH = ROOT / 'production_courseware/phase_eighteen/rds_batch_01'
RETAINED = {
    'SWP-030': 'Using Data to Drive Policy Change',
    'SWP-034': 'Participatory Research and Practice Innovation',
}
CODES = [*RETAINED, *(f'SWP-{n:03}' for n in range(110, 116))]

SHORT = [
    (('SWP-030', 'SWP-110'), 'A council asks whether a new booking option caused higher attendance. A new bus route began the same month. Give five elements of a defensible decision brief.',
     'Define the policy decision and comparison. Bound the observed change to the recorded population. Identify the transport rival. Propose a credible comparison. Give a dated next step.',
     ['Question and contrast', 'Scope of observation', 'Competing explanation', 'Design', 'Policy action']),
    (('SWP-034', 'SWP-111'), 'Active advice clients are easy to interview, and former clients seldom receive calls. Design a five-part qualitative enquiry that tests the claim that waiting does little harm.',
     'Use a shared question, recruit former and current clients independently, make participation accessible, use reflexive open interviews and explain alternative accounts and scope.',
     ['Shared question', 'Purposive recruitment', 'Accessible participation', 'Reflexive inquiry', 'Context and limitations']),
    (('SWP-112',), 'A site has 26 completed and 14 incomplete referrals among observed cases. Another ten are unobserved. Report the observed rate, counts, bounds and implication.',
     'Report 26 of 40 or 65 percent among observed cases, ten unknown, 26 of 50 or 52 percent if none complete, 36 of 50 or 72 percent if all complete, and the need to examine the missing cases.',
     ['Observed count and rate', 'Unknown count', 'Lower bound', 'Upper bound', 'Decision implication']),
    (('SWP-113',), 'Records classify 80 percent of referrals as complete. Interviews indicate that a completion notice sometimes arrives before advice. Draft one five-part joint-display interpretation.',
     'Define the same site and period. Give the counts or rate and the interview finding separately. Explain possible definition mismatch. Flag remaining uncertainty. Check the advice-delivery event.',
     ['Comparable unit', 'Quantitative finding', 'Qualitative finding', 'Interpretation and caveat', 'Verification']),
    (('SWP-114',), 'A dashboard counts reminders as outcomes and managers want to scale the programme. Specify five elements of an evaluation and learning response.',
     'Define an outcome meaningful to residents, describe the reminder mechanism, specify the cohort and verified event, check route and access barriers, and assign a review action and date.',
     ['Outcome', 'Mechanism', 'Indicator', 'Equity and quality', 'Review action']),
    (('SWP-115',), 'A partner requests public data with names replaced by codes. One rare category and the displayed total can reveal a household’s outcome. Give five governance steps.',
     'Confirm lawful purpose and authorisation. Treat the coded data as protected. Assess linkage and reconstruction. Choose controlled or suitably aggregated sharing. Record approval and correction ownership.',
     ['Purpose and authority', 'Status of coded data', 'Disclosure risk', 'Safe release decision', 'Accountability']),
]
ESSAYS = [
    ('Design a study for the fictional Naro Access Network to decide whether to extend private evening callbacks. The register misses people who never booked. A partner wants named stories, and managers report only call counts. Apply all eight RDS courses to the inquiry and policy decision.',
     'Identify policy options and the evidence decision. Co-design and recruit outside the existing register. Specify question, comparator and feasible design. Explain qualitative inquiry and interpretation. Define rates, denominators and uncertainty. Integrate account and event data. Set a theory of change, meaningful indicator and review cycle. Protect participation and data, document limits and report for action.'),
    ('Critique an evaluation claiming that a mobile advice service solved unequal access. A report compares unmatched sites, combines offers with delivered advice, suppresses a rare cell that is recoverable from totals, and omits contradictory interviews. Apply all eight RDS courses to propose a corrected analysis and decision brief.',
     'Frame a bounded policy claim and involve affected communities. Reassess design and competing explanations. Retain contrasting accounts and explain how themes were formed. Rebuild rates with comparable definitions and missingness. Use a joint display to investigate divergence. Restore meaningful indicators and define a review step. Prevent disclosure and document changes. State what can inform action and what requires stronger evidence.'),
]


def rubric(criteria, marks, scoring):
    return [dict(criterion=criterion, marks=marks, scoring=scoring) for criterion in criteria]


def blueprint():
    items = [
        dict(id=f'RDS8-{code}-MCQ-{slot:02}', type='MCQ', marks=1, course_codes=[code], question_binding=None)
        for code in CODES for slot in range(1, 6)
    ]
    for index, (codes, prompt, model, criteria) in enumerate(SHORT, 1):
        items.append(dict(id=f'RDS8-SA-{index:02}', type='SHORT_ANSWER', marks=5,
                          course_codes=list(codes), prompt=prompt, model_answer=model,
                          human_marking_required=True,
                          rubric=rubric(criteria, 1, '0 missing or unsound. 1 accurate reasoning applied to the case.')))
    criteria = [
        'Policy question and meaningful participation (030 and 034)',
        'Study design and defensible numerical inference (110 and 112)',
        'Reflexive interpretation and integration (111 and 113)',
        'Meaningful programme indicators and follow-through (114)',
        'Ethical practice, data stewardship and bounded reporting (115)',
    ]
    scoring = '0 missing or unsafe. 1 limited relevant point. 2 sound reasoning with a gap. 3 coherent applied reasoning with a verifiable action.'
    for index, (prompt, model) in enumerate(ESSAYS, 1):
        items.append(dict(id=f'RDS8-ESSAY-{index:02}', type='ESSAY', marks=15, course_codes=CODES,
                          prompt=prompt, model_answer=model, human_marking_required=True,
                          rubric=rubric(criteria, 3, scoring)))
    return dict(
        status='draft_for_review', school_code='RDS', curriculum_version='RDS-proposed-eight-course-0.1.0',
        provider='ParaLearn CBT', provider_assessment_id=None, provider_contract_verified=False,
        required_courses=CODES, programme_target_course_count=8, draft_catalogue_complete=True,
        curriculum_complete=False, remaining_curriculum_titles=[], retained_course_domains=RETAINED,
        scope_note='Five MCQ slots per course. The six short answers collectively cover the eight courses. Both essays span all eight.',
        proposed_duration_minutes=210, duration_status='Proposed timing for learner and accessibility piloting.',
        marking_policy=dict(
            proposed_pass_percent=70, moderation_required=True, ai_only_finalisation=False,
            rubric_rule='Record human criterion scores, explanations, rubric version and the independent moderator.',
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
