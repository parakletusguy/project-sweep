"""Open evidence and primary professional and partnership benchmarks."""


def ref(code, author, year, title, url, use, limit, short, *, kind='official_or_contextual_source', rank=None):
    row = dict(id=code, author=author, year=year, title=title, url=url,
               use=use, appraisal=limit, kind=kind,
               licence='Open to read at the linked source. Teaching cases and commentary are original.',
               checked_on='2026-11-29', slide_title=short,
               slide_limit='Check the source scope in the learner guide.', link_label=url.split('/')[2])
    if rank:
        row['quartile'] = rank
    return row


REFERENCES = [
    ref('S167', 'IFSW and IASSW', 2018, 'Global Social Work Statement of Ethical Principles',
        'https://www.ifsw.org/global-social-work-statement-of-ethical-principles/',
        'Use dignity, participation, self-determination, privacy and professional integrity in joint decisions.',
        'Global professional principles require contextual application. Verify the relevant legal and professional duties.',
        'Global social work ethical principles'),
    ref('S168', 'IFSW and IASSW', 2020, 'Global Standards for Social Work Education and Training',
        'https://www.ifsw.org/global-standards-for-social-work-education-and-training/',
        'Map governance, curriculum, supervision, resources and learner participation to education quality.',
        'Education and training benchmarks do not themselves confer accreditation, registration or a practice entitlement.',
        'Global social work education standards'),
    ref('S169', 'Federal Republic of Nigeria', 2022, 'Nigerian Council for Social Work Establishment Act 2022',
        'https://static1.squarespace.com/static/63438980e505485cb3299aad/t/63f39a35341b0b524962c540/1676909110848/Nigerian%2BCouncil%2Bfor%2BSocial%2BWork%2BAct%2B2022%2BPublication.pdf',
        'Distinguish the statutory mandate from a training provider’s internal authority.',
        'Read the gazetted text and verify current implementation and applicable practice routes with competent Nigerian authorities.',
        'Nigerian social work legislation'),
    ref('S170', 'OECD', 2026, 'Practical Guidelines for Supporting Locally Led Development',
        'https://www.oecd.org/en/publications/practical-guidelines-for-supporting-locally-led-development_eaecf72b-en/full-report.html',
        'Use co-creation, equitable partnership, local financing and locally led learning to design collaborations.',
        'Policy guidance and examples support inquiry. No single financing or governance arrangement suits every setting.',
        'OECD locally led development guidance'),
    ref('S171', 'CHS Alliance Groupe URD and Sphere', 2024, 'Core Humanitarian Standard on Quality and Accountability',
        'https://handbook.corehumanitarianstandard.org/en/chs/2024',
        'Design feedback, safeguarding, equitable partnerships and accountable organisational responses.',
        'Humanitarian benchmark. Adapt its commitments to the partnership context and verify applicable duties.',
        'Core Humanitarian Standard 2024'),
    ref('S172', 'Nigeria Data Protection Commission', 2025, 'Nigeria Data Protection Act General Application and Implementation Directive',
        'https://ndpc.gov.ng/wp-content/uploads/2025/03/NDP-ACT-GAID-2025-MARCH-20TH.pdf',
        'Identify purpose, minimisation, security and cross-border transfer questions for qualified review.',
        'Actual legal basis and transfer conditions require qualified determinations for the arrangement.',
        'Nigeria data protection guidance'),
    ref('S173', 'Social Work England', 2019, 'Professional Standards',
        'https://www.socialworkengland.org.uk/standards/professional-standards/',
        'Use Standard 4 as an example of reflective professional learning and evidence of practice improvement.',
        'A regulator’s standards for England. Its requirements must not be represented as mandatory in Nigeria.',
        'Professional standards and reflection'),
    ref('R147', 'Abimbola', 2019, 'The Foreign Gaze Authorship in Academic Global Health',
        'https://pmc.ncbi.nlm.nih.gov/articles/PMC6830280/',
        'Examine who controls framing, interpretation, authorship and readership in a collaboration.',
        'Conceptual commentary in global health. It helps frame questions and does not estimate effects of a proposed reform.',
        'Authorship and intended audience', kind='open_contextual_research'),
    ref('R148', 'Hedt-Gauthier et al.', 2019, 'Stuck in the Middle Systematic Review of Authorship in Collaborative Health Research in Africa 2014 to 2016',
        'https://pmc.ncbi.nlm.nih.gov/articles/6830050/',
        'Distinguish representation in lead author positions from broader power over questions, decisions and interpretation.',
        'Review of published health studies from a defined period. Author positions cannot establish contributions or causal effects.',
        'Research authorship and local representation', kind='peer_reviewed_research',
        rank='BMJ Global Health, SCImago 2025 Q1 in Health Policy. https://www.scimagojr.com/journalsearch.php?clean=0&q=21100898934&tip=sid'),
]
