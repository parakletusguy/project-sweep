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
