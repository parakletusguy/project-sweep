# Phase 30 Social Work in Disasters and Conflict

The Phase 29 checkpoint and 25-school rollout plan identify the School of Social Work in Disasters and Conflict as the final courseware batch. The live baseline confirmed 178 active courses, 848 published resources, 34 Academy CBT bindings and 25 closed school-level enrolment settings. DCS had no courses or CBT bindings to retain.

| Code | Course |
| --- | --- |
| SWP-179 | Conflict Analysis Sensitivity and Do No Harm |
| SWP-180 | Displacement Protection and Durable Solutions |
| SWP-181 | Peacebuilding Mediation and Community Dialogue |
| SWP-182 | Trauma Informed Support in Conflict Affected Communities |
| SWP-183 | Disaster Conflict Nexus and Recovery Planning |
| SWP-184 | Conflict Sensitive Recovery Practicum |

The fictional Kalo River District case follows service access, displacement choices, dialogue, non-clinical psychosocial support and recovery after a flood amid pre-existing tensions. The courseware uses CDA, UN, IASC, WHO, ICRC, UNDRR and OECD practice standards and the Nigerian national policy on internal displacement. Research includes the Sierra Leone reconciliation evaluation, the review of psychological first aid, a Somalia displacement study, and IJSDS context on post-conflict resettlement in North-Eastern Nigeria. The evidence register states the limits of applying each source to the case. The 90 formative questions were checked against 2,160 earlier stems. [Curriculum map](production_courseware/phase_thirty/dcs_batch_01/curriculum_alignment.json) · [Evidence register](production_courseware/phase_thirty/dcs_batch_01/research.py)

Each course includes a 12-point learner guide, a three-page practice worksheet, an editable PowerPoint and a slide PDF exported from that deck. The ZIP contains the 24 learning files and a README.

## Assessment and recognition

The [draft exam specification](production_courseware/phase_thirty/dcs_batch_01/school_exam_specification.json) covers 40 unbound MCQ slots, six short answers and two integrated essays for 100 marks. Prompts, model answers and rubrics for written items are held in the private draft. Human marking, independent moderation and an appeal trail apply to written scoring. The proposed 70 percent threshold and 210-minute duration require academic approval and piloting.

Course badges require verified completion. The DCS certificate requires all six courses, a verified comprehensive exam pass and authorised signatures from Founder Prof. Mina Ogbanga and the Head of Learning. The Head of Learning name and signature are pending. School-level enrolment, new assessment activation and credential issuance remain closed.

## Build

Run `scripts/build_dcs_source.py`, `scripts/build_dcs_six_course_exam.py` with its local private written-items input, and `scripts/build_dcs_media.py`. Run Django tests against isolated SQLite. The established LMS workflow uses `dcs-2026-11-30`. The Phase 30 release covers the final six of 150 planned course additions. Assessment verification and academic approval remain separate from publication.

## Verified release

Phase 30 was approved and published through the production LMS on 30 November 2026. Both Academy domains served the 184-course catalogue and all six DCS pages. The production audit counted 872 published resources and verified all 24 new file checksums and guest download guards. Existing Academy course records and all 34 CBT bindings matched the live baseline. All 25 school-level enrolment settings remain closed.


The catalogue audit matched 150 of 150 addition titles and confirmed 25 of 25 schools at their course targets. The title comparison accounts for punctuation and uses the scope documented in the [Phase 11 CPS release](SCHOOL_REFACTOR_PHASE_ELEVEN.md).

The local build passed 235 isolated Django tests and the DCS release smoke test. Visual review covered 152 PDF pages, including 99 slides. The editable PowerPoints passed structural checks. The slide PDFs were exported through LibreOffice.

The first transfer stopped during a PowerPoint upload. A private storage read confirmed the object was absent, and the upload resumed using the original object key. All 24 final file hashes matched before approval.

The six new courses are asset-only. Live verification covered the LMS, private storage and guest access. Signed-in learner downloads, the ParaLearn workspace and native PowerPoint rendering remain unverified. The comprehensive exam remains a private draft for academic review and moderation.

The verified source build was pushed to main as `7f38333b31b4747f4b30f639c8bfb8b58e4e3f2c`. GitHub Actions could not start because of the account billing lock. [GitHub Actions run](https://github.com/remikeks/project-sweep/actions/runs/46398927027)

[One-page report for Prof. Mina](production_courseware/phase_thirty/SWEEP_Phase_30_Report_Prof_Mina.pdf) · [Release record](production_courseware/phase_thirty/build_summary.json)
