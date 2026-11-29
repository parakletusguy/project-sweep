# Phase 25 Global Partnerships Ethics and Professional Standards

The Phase 24 checkpoint and 25-school plan identify Global Partnerships, Ethics and Professional Standards as the next school. The live baseline confirmed 148 active courses, 728 published resources and 25 closed school-level enrolment settings. GPS had no existing courses or CBT bindings. The live audit cleared the six available codes below.

| Code | Course |
| --- | --- |
| SWP-149 | Global Social Work Ethics and Professional Standards |
| SWP-150 | Equitable Partnerships and Localization |
| SWP-151 | Intercultural Practice and Power Accountability |
| SWP-152 | Partnership Governance Agreements and Due Diligence |
| SWP-153 | Professional Quality Assurance and Continuing Development |
| SWP-154 | Global Partnership Design Practicum |

The 18 modules use fictional Bay Reach cases to teach cross-jurisdictional ethics, financing, local decision power, language access, safeguards, quality assurance and a simulated partnership launch. The curriculum draws on IFSW and IASSW standards, Nigerian sources, OECD locally led development guidance, the Core Humanitarian Standard and open research on authorship in African health collaborations. The 90 formative questions were checked against 1,710 earlier stems. [Curriculum map](production_courseware/phase_twenty_five/gps_batch_01/curriculum_alignment.json) · [Evidence register](production_courseware/phase_twenty_five/gps_batch_01/research.py)

The learning archive contains 12-point guides, three-page worksheets, editable PowerPoints and slide PDFs exported from those decks. Each course has four resources.

## Assessment and recognition

The [draft exam specification](production_courseware/phase_twenty_five/gps_batch_01/school_exam_specification.json) covers all six courses. Forty unbound multiple-choice slots, six short answers and two essays total 100 marks. Written prompts, model answers and rubrics are held in the private workspace. Written scoring requires human marking and independent moderation. The proposed 70 percent threshold and 210-minute duration require piloting.

Course badges require verified completion. The GPS certificate requires all six courses, a pass in the verified comprehensive exam and authorised signatures from Founder Prof. Mina Ogbanga and the Head of Learning. The Head of Learning name and signature are pending. GPS school-level enrolment, new assessment activation and credential issuance remain closed.

## Build

Run `scripts/build_gps_source.py`, `scripts/build_gps_six_course_exam.py` with its private written-items input, and `scripts/build_gps_media.py`. Run Django tests against isolated SQLite. The established LMS workflow uses the `gps-2026-11-29` release. [Phase 26 checkpoint for Social Work and Environmental Sustainability](production_courseware/phase_twenty_five/next_phase.json)
