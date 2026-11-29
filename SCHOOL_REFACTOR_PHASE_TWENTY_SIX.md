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

## Verified release

Phase 26 was approved and published through the production LMS on 29 November 2026. Both Academy domains served the 160-course catalogue and all six SUS pages. The production audit counted 776 published resources and verified all 24 new file checksums and guest download guards. Existing Academy course records and all 34 CBT bindings matched the live baseline. All 25 school-level enrolment settings remain closed.

The local build passed 235 isolated Django tests and the SUS release smoke test. Visual review covered 147 PDF pages, including 95 slides. The editable PowerPoints passed structural checks. The slide PDFs were exported through LibreOffice.

The six new courses are asset-only. Live verification covered the LMS, private storage and guest access. Signed-in learner downloads, the ParaLearn workspace and native PowerPoint rendering remain unverified. The comprehensive exam remains a private draft for academic review and moderation.

The verified source build was pushed to main as `3a1b476cdd70e2e28c40be8b896d2d9adf6a142c`. GitHub Actions could not start because of the account billing lock. [GitHub Actions run](https://github.com/remikeks/project-sweep/actions/runs/46288171938)

[One-page report for Prof. Mina](production_courseware/phase_twenty_six/SWEEP_Phase_26_Report_Prof_Mina.pdf) · [Release record](production_courseware/phase_twenty_six/build_summary.json)
