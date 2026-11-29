"""Evidence and limits for the LMI learner materials."""


def note(code, author, year, title, url, use, appraisal, heading, limit, rank=None):
    row = dict(id=code, author=author, year=year, title=title, url=url, use=use, appraisal=appraisal,
               kind='peer_reviewed_research' if rank else ('contextual_scholarship' if code == 'R110' else 'practice_guidance'),
               licence='Original teaching cases and commentary, with a link to the issuing body or publisher.',
               checked_on='2026-11-29', slide_title=heading, slide_limit=limit,
               link_label=url.split('://', 1)[1] if 'doi.org' in url else url.split('/')[2])
    if rank:
        row['quartile'] = rank
    return row


IMPLEMENTATION = 'SJR 2025 Q1 Health Policy, https://www.scimagojr.com/journalsearch.php?q=5700191210&tip=sid'
REFERENCES = [
    note('S109', 'World Health Organization', 2022, 'WHO guidelines on mental health at work',
         'https://www.who.int/publications/i/item/9789240053052',
         'Assess organisational risks and build work-level, manager and worker support.',
         'Evidence-based global guidance. Individual accommodations and clinical responses require appropriate local expertise.',
         'Mental health at work', 'Address work design and involve staff.'),
    note('S110', 'United States Government Accountability Office', 2025, 'Standards for Internal Control in the Federal Government',
         'https://www.gao.gov/greenbook', 'Design proportional controls for objectives, risks, operations, reporting and compliance.',
         'US federal standard used as a control-design benchmark. It does not set Nigerian legal or grant requirements.',
         'Internal control design', 'Apply local rules and independent checks.'),
    note('S111', 'Corporate Affairs Commission, Nigeria', 2020, 'Companies and Allied Matters Act, 2020',
         'https://www.cac.gov.ng/wp-content/uploads/2020/12/CAMA-NOTE-BOOK-FULL-VERSION.pdf',
         'Identify where Nigerian incorporated-trustee requirements and governing documents apply.',
         'Use Part F when relevant and check amendments and current CAC procedures. Entity-specific legal and filing obligations require verification.',
         'Nigerian incorporated trustees', 'Check legal form, constitution and current procedures.'),
    note('S112', 'OECD', 2026, 'Practical Guidelines for Supporting Locally Led Development',
         'https://www.oecd.org/en/publications/practical-guidelines-for-supporting-locally-led-development_eaecf72b-en/full-report/action-area-equitable-partnership-approaches_e69035a9.html',
         'Assess co-decision, proportional due diligence, shared risk and funding for local participation.',
         'Practice guidance for development co-operation. Negotiate procedures and authority for each context.',
         'Equitable partnership approaches', 'Make decision power and full costs explicit.'),
    note('S113', 'OECD', 2024, 'Effective Results Frameworks for Sustainable Development',
         'https://doi.org/10.1787/aaa4bb52-en', 'Align strategy, indicators, participation and learning across portfolios.',
         'Development co-operation guidance. Choose methods and thresholds relevant to the service and decision.',
         'Results frameworks', 'Tie indicators to decisions and local priorities.'),
    note('S114', 'Institute for Healthcare Improvement', 2026, 'Model for Improvement: Testing Changes',
         'https://www.ihi.org/library/model-for-improvement/testing-changes', 'Plan, observe and learn from small changes before scaling.',
         'Living practice resource accessed in 2026. A small PDSA test provides local learning and has limited causal scope.',
         'Small tests of change', 'Define a prediction and a review action.'),
    note('S115', 'International Federation of Social Workers', 2018, 'Global Social Work Statement of Ethical Principles',
         'https://www.ifsw.org/global-social-work-statement-of-ethical-principles/',
         'Use dignity, participation, self-determination and confidentiality to evaluate management decisions.',
         'Professional guidance. Apply with local obligations and organisational procedures.',
         'Social work ethical principles', 'Protect dignity, participation and confidentiality.'),
    note('R108', 'Christopher Shea and colleagues', 2014, 'Organizational readiness for implementing change: a psychometric assessment of a new measure',
         'https://doi.org/10.1186/1748-5908-9-7', 'Distinguish commitment to a specific change from confidence in collective ability to carry it out.',
         'Open access measurement study supported readiness assessment in its settings. Check group agreement and contextual fit before scoring another workplace.',
         'Organisational readiness', 'Assess commitment and collective capability.', IMPLEMENTATION),
    note('R109', 'Eleftherios Giovanis and colleagues', 2026, 'Systematic review update of organisational-level mental health promotion interventions',
         'https://doi.org/10.1007/s00420-025-02193-0', 'Examine work-level interventions and appraise the evidence before transfer.',
         'Open access review across healthcare, construction and telework. Heterogeneity limits claims of uniform benefits.',
         'Work-level wellbeing interventions', 'Study local conditions and measure unintended effects.',
         'SJR 2025 Q1 Public Health, Environmental and Occupational Health, https://www.scimagojr.com/journalsearch.php?q=29224&tip=sid'),
    note('R110', 'Fidelis Bukie Fidelis and Akwa Ezekiel Ime', 2026, 'Assessment of social worker services: A study of years of experience, resource availability in Federal Neuro Psychiatric hospital, Cross River State',
         'https://www.ijsds.org/article/assessment-of-social-worker-services-a-study-of-years-of-experience-resource-availability-in-federal-neuro-psychiatric-hospital-cross-river-state%2B10.67007-ijsds-2026-v2_i10_002',
         'Prompt questions about staffing, experience and resources in a Nigerian service setting.',
         'Contextual IJSDS study of a named facility. Use as a local enquiry prompt. No universal staffing ratio or journal quartile is claimed.',
         'Staffing and resources in Cross River', 'Use site-specific evidence to frame local questions.'),
    note('R111', 'Laura J. Damschroder and colleagues', 2025, 'The Consolidated Framework for Implementation Research (CFIR) User Guide: a five-step guide for conducting implementation research using the framework',
         'https://doi.org/10.1186/s13012-025-01450-7', 'Identify context, resources, roles and other implementation determinants before and during change.',
         'Open access methods guide. Use determinants to structure local enquiry and select outcomes separately.',
         'Diagnosing implementation conditions', 'Link local barriers to a defensible change plan.', IMPLEMENTATION),
]
