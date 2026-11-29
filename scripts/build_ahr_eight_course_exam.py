"""Build the draft mixed ParaLearn school exam for all eight AHR courses."""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from schools.exam_blueprints import validate_blueprint

BATCH = ROOT / 'production_courseware/phase_twenty_one/ahr_batch_01'
RETAINED = {
    'SWP-022': 'Foundations of Forensic Social Work',
    'SWP-023': 'Diversion Programs & Restorative Justice',
    'SWP-024': 'Reentry Planning & Community Reintegration',
    'SWP-029': 'Legislative Advocacy & Coalition Building',
}
CODES = [*RETAINED, *(f'SWP-{number:03}' for number in range(129, 133))]

SHORT = [
    (('SWP-022', 'SWP-129'), 'A worker has a resident’s account, an undated summary of the African Charter and a potentially time-sensitive notice. Give five elements of a safe response.',
     'Attribute the account, verify the source, define role limits, refer the deadline to qualified advice and record the next action.',
     ['Attribution', 'Current authority', 'Role boundary', 'Timely referral', 'Record']),
    (('SWP-023',), 'A family requests restorative dialogue for a fictional case and one participant is uncertain. Give five checks before recommending a route.',
     'Check eligibility and authority, informed choice, safety, alternatives and how a qualified service would follow up.',
     ['Eligibility', 'Voluntariness', 'Safety', 'Alternatives', 'Follow-up']),
    (('SWP-024', 'SWP-130'), 'A person near release lacks the documents for a referral and can use a shared phone only. Give five steps to protect continuity.',
     'Verify urgency, establish a safe channel, contact a qualified receiving role, record only needed facts and confirm fallback and follow-up.',
     ['Urgency', 'Safe contact', 'Receiving role', 'Minimum facts', 'Fallback']),
    (('SWP-029', 'SWP-131'), 'A service team can pilot a small intake change, while the coalition seeks a larger policy change. Give five parts of an accountable campaign brief.',
     'State the audience and specific request, map authorities, include excluded people, use protected evidence and set a review date.',
     ['Decision', 'Authority', 'Participation', 'Evidence', 'Review']),
    (('SWP-132',), 'A pilot records 25 completions among 40 requests, with six results still unknown. Give the rate and four reasonable review steps.',
     'Report 62.5 percent among recorded requests, preserve the six unknowns, identify pre-entry exclusion, check affected groups and assign a safe next action.',
     ['Rate', 'Unknowns', 'Coverage', 'Inclusion', 'Action']),
    (('SWP-129', 'SWP-130'), 'A participant cannot use the official route without an interpreter. Give five elements of the proposed accommodation and referral check.',
     'Ask preferences, verify the applicable route, confirm a safe interpreter, protect information and check receipt and next steps.',
     ['Preference', 'Route', 'Accommodation', 'Privacy', 'Follow-up']),
]
ESSAYS = [
    ('A service replaces walk-in help with a digital form. People returning from custody cannot submit expected documents, and a coalition wants to publicise allegations. Use all eight AHR courses to design individual support and systemic advocacy.',
     'Set forensic boundaries, preserve voluntary safeguards, protect reentry continuity, verify legislative or operational authority, check legal sources, document and confirm referrals, co-design a proportionate campaign and verify implementation and access.'),
    ('An inquiry pilot is announced as a success, but hearing deadlines, interpretation gaps and unresolved cases remain. Use all eight AHR courses to propose an accountable corrective plan.',
     'Separate facts from findings, consider qualified and voluntary justice routes, preserve reentry follow-up, map coalition and policy authority, verify rights and accommodations, check referrals and privacy, include missed groups and document a safe adapt or pause decision.'),
]


def rubric(criteria, marks, scoring):
    return [dict(criterion=criterion, marks=marks, scoring=scoring) for criterion in criteria]


def blueprint():
    items = [
        dict(id=f'AHR8-{code}-MCQ-{slot:02}', type='MCQ', marks=1, course_codes=[code], question_binding=None)
        for code in CODES for slot in range(1, 6)
    ]
    for index, (codes, prompt, model, criteria) in enumerate(SHORT, 1):
        items.append(dict(id=f'AHR8-SA-{index:02}', type='SHORT_ANSWER', marks=5,
                          course_codes=list(codes), prompt=prompt, model_answer=model,
                          human_marking_required=True,
                          rubric=rubric(criteria, 1, '0 missing or unsound. 1 accurate reasoning applied to the case.')))
    criteria = [
        'Forensic boundaries and voluntary diversion safeguards (022 and 023)',
        'Reentry continuity and protected referral (024 and 130)',
        'Coalition authority and legal sources (029 and 129)',
        'Rights-based design and participation (131)',
        'Outcome verification and accountable next action (132)',
    ]
    scoring = '0 missing or unsafe. 1 limited relevant point. 2 sound reasoning with a gap. 3 coherent applied reasoning with a verifiable action.'
    for index, (prompt, model) in enumerate(ESSAYS, 1):
        items.append(dict(id=f'AHR8-ESSAY-{index:02}', type='ESSAY', marks=15, course_codes=CODES,
                          prompt=prompt, model_answer=model, human_marking_required=True,
                          rubric=rubric(criteria, 3, scoring)))
    return dict(
        status='draft_for_review', school_code='AHR', curriculum_version='AHR-proposed-eight-course-0.1.0',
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
