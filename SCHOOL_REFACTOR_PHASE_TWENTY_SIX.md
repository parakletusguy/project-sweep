# Phase 26 Social Work and Environmental Sustainability

The Phase 25 checkpoint and 25-school rollout plan identify Social Work and Environmental Sustainability as the next school. The live baseline confirmed 154 active courses, 752 published resources, 34 existing Academy course CBT bindings and 25 closed school-level enrolment settings. SUS had no existing courses or CBT bindings. The live audit cleared the following codes.

| Code | Course |
| --- | --- |
| SWP-155 | Sustainability Systems and Social Work Practice |
| SWP-156 | Sustainable Institutions Procurement and Operations |
| SWP-157 | Circular Economy Waste and Community Wellbeing |
| SWP-158 | Environmental Education and Behaviour Change |
| SWP-159 | Sustainability Indicators and Impact Reporting |
| SWP-160 | Institutional Sustainability Action Practicum |

The 18 modules follow the fictional Abeni Learning Centre through service-access analysis, procurement, circular recovery, environmental education, reporting and a simulated institutional pilot. The courseware draws on IFSW eco-social policy, the 2026 UNESCO guidance for Education for Sustainable Development, UNEP guidance, Nigerian waste regulations, GRI 306, the GHG Protocol and open IJSDS and PLOS ONE research. The 90 formative questions were checked against 1,800 earlier stems. [Curriculum map](production_courseware/phase_twenty_six/sus_batch_01/curriculum_alignment.json) · [Evidence register](production_courseware/phase_twenty_six/sus_batch_01/research.py)

Each course includes a 12-point learner guide, a three-page worksheet, an editable PowerPoint and a slide PDF exported from that deck. The archive contains the 24 learning files and the package README.

## Assessment and recognition

The [draft exam specification](production_courseware/phase_twenty_six/sus_batch_01/school_exam_specification.json) covers all six courses with 40 unbound MCQ slots, six short answers and two integrated essays for 100 marks. Written prompts, model answers and rubrics are in the private draft. Written scoring requires human marking, independent moderation and an appeal trail. The proposed 70 percent threshold and 210-minute duration require piloting.

Course badges follow verified course completion. The SUS school certificate requires completion of all six courses, a verified exam pass and authorised signatures from Founder Prof. Mina Ogbanga and the Head of Learning. The Head of Learning name and signature are pending. SUS school-level enrolment, new assessment activation and credential issuance remain closed.

## Build

Run `scripts/build_sus_source.py`, `scripts/build_sus_six_course_exam.py` with its local private written-items input, and `scripts/build_sus_media.py`. Run the Django test suite with isolated SQLite. The established LMS workflow uses `sus-2026-11-29`. [Phase 27 checkpoint for Social Work and the SDGs](production_courseware/phase_twenty_six/next_phase.json)
