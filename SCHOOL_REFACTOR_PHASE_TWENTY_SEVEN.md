# Phase 27 Social Work and the SDGs

The Phase 26 checkpoint and 25-school rollout plan identify Social Work and the SDGs as the next school. The live baseline confirmed 160 active courses, 776 published resources, 34 Academy course CBT bindings and 25 closed school-level enrolment settings. SDG had no existing courses or CBT bindings. The live audit cleared the following codes.

| Code | Course |
| --- | --- |
| SWP-161 | SDG Architecture Targets and Social Work Roles |
| SWP-162 | Localizing the SDGs through Community Planning |
| SWP-163 | Poverty Inequality Gender and Inclusion across SDGs |
| SWP-164 | SDG Indicators Data and Accountability |
| SWP-165 | SDG Partnerships Financing and Policy Coherence |
| SWP-166 | Integrated SDG Action Plan Practicum |

The 18 modules use fictional Irewa District cases to connect official target wording with local planning, equity, measurement, financing and accountable decisions. Evidence includes the 2030 Agenda, IFSW policy, UN guidance for local reviews, Nigeria’s voluntary national review and multidimensional poverty survey, the current UN indicator framework, the Sevilla Commitment and research published in IJSDS and journals ranked Q1 by SCImago. The 90 formative questions were checked against 1,890 earlier stems. [Curriculum map](production_courseware/phase_twenty_seven/sdg_batch_01/curriculum_alignment.json) · [Evidence register](production_courseware/phase_twenty_seven/sdg_batch_01/research.py)

Each course includes a 12-point learner guide, a three-page worksheet, an editable PowerPoint and a slide PDF exported from that deck. The archive contains the 24 learning files and a README. The Academy-wide transcript and recorded-lesson work remains outside this materials release.

## Assessment and recognition

The [draft exam specification](production_courseware/phase_twenty_seven/sdg_batch_01/school_exam_specification.json) contains 40 unbound MCQ slots, six short answers and two integrated essays for 100 marks. The written prompts, model answers and rubrics are in the private draft. Written scoring requires human marking, independent moderation and an appeal trail. The proposed 70 percent threshold and 210-minute duration require academic approval and piloting.

Course badges follow verified course completion. The SDG school certificate requires completion of all six courses, a verified exam pass and authorised signatures from Founder Prof. Mina Ogbanga and the Head of Learning. The Head of Learning name and signature are pending. School-level enrolment, new assessment activation and credential issuance remain closed.

## Build

Run `scripts/build_sdg_source.py`, `scripts/build_sdg_six_course_exam.py` with its local private written-items input, and `scripts/build_sdg_media.py`. Run Django tests against isolated SQLite. The established LMS workflow uses `sdg-2026-11-29`. [Phase 28 checkpoint for the School of Social Work Nigerian Content and Community Development Planning](production_courseware/phase_twenty_seven/next_phase.json)
