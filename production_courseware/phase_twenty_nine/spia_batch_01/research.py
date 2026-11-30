"""Gazetted upstream instruments, regulator guidance and open research."""


def ref(code, author, year, title, url, use, limitation, short, *, kind="official_or_contextual_source", licence=None, rank=None):
    row = dict(id=code, author=author, year=year, title=title, url=url, use=use, appraisal=limitation,
               kind=kind, checked_on="2026-11-30", slide_title=short, link_label=url.split("/")[2],
               slide_limit="See the learner guide for the source's scope and limitations.",
               licence=licence or "Free to read at source. Teaching cases and commentary are original.")
    if rank:
        row["quartile"] = rank
    return row


REFERENCES = [
    ref("S199", "Federal Republic of Nigeria", 2021, "Petroleum Industry Act 2021, Act No. 6, Chapter 3",
        "https://br2025.nuprc.gov.ng/media/ggwk4wxe/petroleum-industry-act-2021.pdf",
        "Read sections 234–257 for settlor, governance, funding, planning, audit and reporting provisions.",
        "Use the operative text and current project-specific instruments. The legal examples do not settle eligibility, liability or approvals.",
        "Petroleum Industry Act, Chapter 3"),
    ref("S200", "Federal Republic of Nigeria and NUPRC", 2022,
        "Nigeria Upstream Petroleum Host Communities Development Regulations, S.I. No. 45 of 2022",
        "https://nuprc.gov.ng/upload/nuprc_laws/Nigerian_Upstream_Petroleum_Host_Regulations_2022_2945d71fdcd59de817ea7224.pdf",
        "Identify the gazetted upstream implementation framework and check the current regulator register.",
        "Gazetted instrument linked from the current NUPRC register. Verify the applicable version and current regulator procedure for the case.",
        "Gazetted upstream regulations"),
    ref("S201", "NUPRC", 2026, "NUPRC Draft Regulations register",
        "https://nuprc.gov.ng/laws/regulations/draft",
        "Compare draft notices with the gazetted register before applying a proposed rule.",
        "The register lists consultation texts and may change. Use the gazetted register to verify an operative instrument.",
        "Consultation draft for source screening"),
    ref("S202", "NUPRC", 2026, "HostComply Public Registry and Community Project Tracker",
        "https://hostcomply.nuprc.gov.ng/",
        "Locate public upstream trust and project records and verify their coverage, status and dates.",
        "Live registry consulted in 2026. A registry entry, missing record or progress label is not a substitute for authorised records or field verification.",
        "NUPRC trust and project registry"),
    ref("S203", "EITI", 2023, "EITI Standard 2023",
        "https://eiti.org/eiti-standard",
        "Use extractive disclosure concepts, including social expenditures, to compare reporting scope and evidence.",
        "Transparency benchmark. It does not authorise spending or replace the PIA reporting chain.",
        "EITI transparency benchmark"),
    ref("S204", "OHCHR", 2011, "Guiding Principles on Business and Human Rights",
        "https://digitallibrary.un.org/record/720245?ln=en",
        "Use Principle 31 to examine accessibility, predictability, equity and dialogue in grievance systems.",
        "International benchmark. Use authorised procedures, emergency contacts and competent routes in actual cases.",
        "OHCHR grievance effectiveness principles"),
    ref("R158", "Egbon, Idemudia and Amaeshi", 2018,
        "Shell Nigeria's Global Memorandum of Understanding and Corporate-Community Accountability Relations",
        "https://www.pure.ed.ac.uk/ws/portalfiles/portal/29017282/Egbon_etal_2016_AAAJ_Shell_Nigerias_Global_Memorandum.pdf",
        "Compare upward reporting and accountability to residents in a pre-PIA corporate-community arrangement.",
        "Historical qualitative case. It does not evaluate current statutory trusts or estimate the effect of the PIA.",
        "Niger Delta accountability case", kind="peer_reviewed_research", licence="Free to read in the University of Edinburgh repository.",
        rank="Accounting, Auditing & Accountability Journal, SCImago 2025 Q1 in Accounting. https://www.scimagojr.com/journalsearch.php?clean=0&q=130105&tip=sid"),
    ref("R159", "Babatunde and Oyemakinde", 2026, "Rethinking the Effectiveness of Statutory Resource Allocation to Drive Sustainable Development in Nigeria",
        "https://oaulj.oauife.edu.ng/index.php/oaulj/article/download/168/76/664",
        "Use a recent Nigerian legal analysis to identify questions about governance, resources and local outcomes.",
        "Legal analysis. Its assessment should be tested against audited receipts, direct field evidence and community feedback.",
        "Recent HCDT legal analysis", kind="peer_reviewed_research"),
    ref("R160", "Obuzor and Emeodu", 2025, "Oil Resource Crisis and Social Work Intervention in Emohua Local Government Area, Rivers State, Nigeria",
        "https://www.ijsds.org/papers/e343acde-7d37-4abc-bfb2-21a4bb21e9f2",
        "Use the IJSDS abstract to frame social work, livelihoods, participation and referral questions.",
        "The public abstract describes qualitative secondary-data analysis and does not establish a causal intervention effect.",
        "IJSDS Emohua social work context", kind="peer_reviewed_research"),
]
