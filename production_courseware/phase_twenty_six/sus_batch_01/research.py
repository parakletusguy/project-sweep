"""Official practice benchmarks and open research for environmental sustainability."""

Q1 = ('PLOS ONE, SCImago 2025 Q1 in Multidisciplinary. '
      'https://www.scimagojr.com/journalrank.php?openaccess=true&ord=desc&order=cd&year=2025')


def ref(code, author, year, title, url, use, limit, short, *, kind='official_or_contextual_source', rank=None):
    row = dict(id=code, author=author, year=year, title=title, url=url,
               use=use, appraisal=limit, kind=kind,
               licence='Open to read at the linked source. Teaching cases and commentary are original.',
               checked_on='2026-11-29', slide_title=short,
               slide_limit='Check the scope and limitations in the learner guide.', link_label=url.split('/')[2])
    if rank:
        row['quartile'] = rank
    return row


REFERENCES = [
    ref('S174', 'IFSW', 2022, 'The Role of Social Workers in Advancing a New Eco-Social World',
        'https://www.ifsw.org/the-role-of-social-workers-in-advancing-a-new-eco-social-world/',
        'Connect social and environmental justice, participation and collective action.',
        'International professional policy. Verify local duties, jurisdiction and referral arrangements separately.',
        'IFSW eco-social practice policy'),
    ref('S175', 'Kohl et al. and UNESCO', 2026, 'Driving Sustainability in Education through a Whole-Institution Approach',
        'https://www.unesco.org/en/articles/driving-sustainability-education-through-whole-institution-approach',
        'Link institutional governance, operations, teaching and community partnerships.',
        'Action-research guidance from participating institutions. Adapt entry points and verify local outcomes.',
        'UNESCO whole-institution guidance'),
    ref('S176', 'UNEP', 2021, 'Sustainable Public Procurement Implementation Guidelines, Second Edition',
        'https://wedocs.unep.org/items/5d5e3783-579c-46e2-b06a-114d81bc310d',
        'Define sustainability objectives, consult the market and verify contract performance.',
        'Implementation guidance. Applicable procurement rules, institutional authority and evidence terms govern a real tender.',
        'UNEP sustainable procurement guidance'),
    ref('S177', 'UNEP and ISWA', 2024, 'Global Waste Management Outlook 2024',
        'https://wedocs.unep.org/handle/20.500.11822/44939',
        'Compare prevention, reuse, recycling and disposal in a material system.',
        'Global synthesis and scenarios. Obtain local flow, operator, safety and service evidence before implementation.',
        'UNEP global waste outlook'),
    ref('S178', 'Federal Republic of Nigeria', 2009, 'National Environmental Sanitation and Wastes Control Regulations',
        'https://nesrea.gov.ng/wp-content/uploads/2025/05/Sanitation_and_Wastes_Control_Regulations-2009.pdf',
        'Identify waste handling controls and responsible operators for local verification.',
        'Official gazetted text. Confirm current federal, state and local requirements and material-specific duties with competent authorities.',
        'Nigeria sanitation and waste regulations'),
    ref('S179', 'UNESCO', 2026, 'New Guidance Tools for Education for Sustainable Development',
        'https://www.unesco.org/en/articles/unesco-launches-new-guidance-tools-strengthen-education-sustainable-development-education-systems',
        'Align sustainability competencies, participatory learning and performance evidence.',
        'International action-research tools. Adapt accessibility and context and measure local learning.',
        'UNESCO sustainability learning and assessment'),
    ref('S180', 'Global Sustainability Standards Board', 2020, 'GRI 306 Waste 2020',
        'https://www.globalreporting.org/publications/documents/english/gri-306-waste-2020/',
        'Define waste impacts, generation, diversion, disposal and supporting method notes.',
        'Reporting standard for relevant impacts. Classroom examples demonstrate selected concepts without a claim of GRI conformance.',
        'GRI waste reporting standard'),
    ref('S181', 'WRI and WBCSD', 2004, 'GHG Protocol Corporate Accounting and Reporting Standard',
        'https://ghgprotocol.org/corporate-standard',
        'Set inventory boundaries and distinguish direct, purchased-energy and other indirect emissions.',
        'Apply current guidance and documented factors for formal inventories. Worked examples use fictional factors.',
        'GHG Protocol inventory boundaries'),
    ref('R149', 'Ortuka and Ogbanga', 2026, 'Sustainable Waste Management Practices and Student Engagement',
        'https://www.ijsds.org/api/pdf/bcda0823-25a2-4ae6-9343-ce4061dd87ae.pdf',
        'Use the University of Port Harcourt-focused review to frame campus participation and infrastructure questions.',
        'IJSDS desktop synthesis. Nigerian primary evidence is sparse and the review does not establish a causal effect at the university.',
        'IJSDS campus waste and engagement review', kind='peer_reviewed_research'),
    ref('R150', 'Chukwuone et al.', 2022, 'Household Waste Disposal and Plastic Reduction Participation in Lagos',
        'https://pmc.ncbi.nlm.nih.gov/articles/PMC9049445/',
        'Consider service access and distinguish reported willingness from observed disposal practice.',
        'Cross-sectional Lagos household study. Statistical associations and reported intentions do not establish effects of a new intervention.',
        'Lagos household waste study', kind='peer_reviewed_research', rank=Q1),
    ref('R151', 'Salazar et al.', 2021, 'Using Normative Messages to Reduce Waste',
        'https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0261734',
        'Use a randomized field experiment on straw use to discuss testing a single message against an observable behaviour.',
        'One leisure site in Portugal and a specific product choice. Verify local transfer and preserve access for people who need the product.',
        'Field experiment on waste messages', kind='peer_reviewed_research', rank=Q1),
]
