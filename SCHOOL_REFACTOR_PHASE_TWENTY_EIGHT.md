# Phase 28 Social Work Nigerian Content and Community Development Planning

The Phase 27 checkpoint and 25-school rollout plan identify Social Work Nigerian Content and Community Development Planning as the next school. The live baseline confirmed 166 active courses, 800 published resources, 34 Academy course CBT bindings and 25 closed school-level enrolment settings. SNC had no existing courses or CBT bindings. The live audit cleared the following codes.

| Code | Course |
| --- | --- |
| SWP-167 | Nigerian Content Policy and Social Work Roles |
| SWP-168 | Community Assets Needs and Development Planning |
| SWP-169 | Local Supplier Participation and Enterprise Readiness |
| SWP-170 | Inclusive Skills Employment and Community Linkages |
| SWP-171 | Stakeholder Accountability and Content Monitoring |
| SWP-172 | Nigerian Content Community Plan Practicum |

The 18 modules use fictional Oroko district cases to connect Nigerian content requirements with community planning, supplier capability, skills pathways, accountability and an applied practicum. The legal evidence compares the Nigerian Oil and Gas Industry Content Development Act, the 2024 compliance directive, current NCDMB resources and the distinct Petroleum Industry Act host community trust framework. The curriculum also uses ILO and EITI benchmarks, peer-reviewed open research including a study in a journal ranked Q2 by SCImago, and IJSDS context from the published Emohua abstract. Verify project-specific Nigerian requirements with the competent authority. The 90 formative questions were checked against 1,980 earlier stems. [Curriculum map](production_courseware/phase_twenty_eight/snc_batch_01/curriculum_alignment.json) · [Evidence register](production_courseware/phase_twenty_eight/snc_batch_01/research.py)

Each course includes a 12-point learner guide, a three-page worksheet, an editable PowerPoint and a slide PDF exported from that deck. The archive contains the 24 learning files and a README.

## Assessment and recognition

The [draft exam specification](production_courseware/phase_twenty_eight/snc_batch_01/school_exam_specification.json) contains 40 unbound MCQ slots, six short answers and two integrated essays for 100 marks. The written prompts, model answers and rubrics are in the private draft. Written scoring requires human marking, independent moderation and an appeal trail. The proposed 70 percent threshold and 210-minute duration require academic approval and piloting.

Course badges follow verified course completion. The SNC school certificate requires completion of all six courses, a verified exam pass and authorised signatures from Founder Prof. Mina Ogbanga and the Head of Learning. The Head of Learning name and signature are pending. School-level enrolment, new assessment activation and credential issuance remain closed.

## Build

Run `scripts/build_snc_source.py`, `scripts/build_snc_six_course_exam.py` with its local private written-items input, and `scripts/build_snc_media.py`. Run Django tests against isolated SQLite. The established LMS workflow uses `snc-2026-11-29`. [Phase 29 checkpoint for the School of Social Work and the Petroleum Industry Act](production_courseware/phase_twenty_eight/next_phase.json)

## Verified release

Phase 28 was approved and published through the production LMS on 30 November 2026. Both Academy domains served the 172-course catalogue and all six SNC pages. The production audit counted 824 published resources and verified all 24 new file checksums and guest download guards. Existing Academy course records and all 34 CBT bindings matched the live baseline. All 25 school-level enrolment settings remain closed.

The local build passed 235 isolated Django tests and the SNC release smoke test. Visual review covered 154 PDF pages, including 100 slides. The editable PowerPoints passed structural checks. The slide PDFs were exported through LibreOffice.

The six new courses are asset-only. Live verification covered the LMS, private storage and guest access. Signed-in learner downloads, the ParaLearn workspace and native PowerPoint rendering remain unverified. The comprehensive exam remains a private draft for academic review and moderation.

The verified source build was pushed to main as `e258b880c677cfe30652c28fdc2f049b68b0c87b`. GitHub Actions could not start because of the account billing lock. [GitHub Actions run](https://github.com/remikeks/project-sweep/actions/runs/46321215045)

[One-page report for Prof. Mina](production_courseware/phase_twenty_eight/SWEEP_Phase_28_Report_Prof_Mina.pdf) · [Release record](production_courseware/phase_twenty_eight/build_summary.json)
