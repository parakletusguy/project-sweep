# Phase 29 Social Work and the Petroleum Industry Act

The Phase 28 checkpoint and 25-school rollout plan identify the School of Social Work and the Petroleum Industry Act as the next school. Before assigning codes, the live audit confirmed 172 active courses, 824 published resources, 34 existing Academy CBT bindings and 25 closed school-level enrolment settings. SPIA had no existing courses or CBT bindings.

| Code | Course |
| --- | --- |
| SWP-173 | Petroleum Industry Act and Social Work Practice Boundaries |
| SWP-174 | Host Community Trust Structures and Governance |
| SWP-175 | Participatory Needs Assessment and Development Plans |
| SWP-176 | Trust Project Selection Budgets and Accountability |
| SWP-177 | Grievance Handling Inclusion and Conflict Prevention |
| SWP-178 | Host Community Development Planning Practicum |

The 18 modules use the fictional Orumi Creek case to teach statutory roles, trust governance, participatory planning, budgets, grievance handling and accountable delivery. The curriculum uses Chapter 3 of the Petroleum Industry Act and the gazetted upstream host communities regulations. The NUPRC draft register supports practice in checking whether a proposed rule has been gazetted. Further evidence includes the NUPRC HostComply registry, EITI and OHCHR benchmarks, open research in a journal ranked Q1 in Accounting by SCImago, a recent Nigerian legal analysis and a published IJSDS abstract. The 90 formative questions were checked against 2,070 earlier stems. [Curriculum map](production_courseware/phase_twenty_nine/spia_batch_01/curriculum_alignment.json) · [Evidence register](production_courseware/phase_twenty_nine/spia_batch_01/research.py)

Each course includes a 12-point learner guide, a three-page worksheet, an editable PowerPoint and a slide PDF exported from that deck. The ZIP contains the 24 learning files and a README.

## Assessment and recognition

The [draft exam specification](production_courseware/phase_twenty_nine/spia_batch_01/school_exam_specification.json) covers 40 unbound MCQ slots, six short answers and two integrated essays for 100 marks. The written prompts, model answers and rubrics are in the private draft. Written scoring requires human marking, independent moderation and an appeal trail. The proposed 70 percent threshold and 210-minute duration require academic approval and piloting.

Badges follow verified course completion. The SPIA certificate requires completing all six courses, passing the verified comprehensive exam and obtaining authorised signatures from Founder Prof. Mina Ogbanga and the Head of Learning. The Head of Learning name and signature are pending. School-level enrolment, new assessment activation and credential issuance remain closed.

## Build

Run `scripts/build_spia_source.py`, `scripts/build_spia_six_course_exam.py` with its local private written-items input, and `scripts/build_spia_media.py`. Run Django tests against isolated SQLite. The established LMS workflow uses `spia-2026-11-30`. [Phase 30 checkpoint for the School of Social Work in Disasters and Conflict](production_courseware/phase_twenty_nine/next_phase.json)

## Verified release

Phase 29 was approved and published through the production LMS on 30 November 2026. Both Academy domains served the 178-course catalogue and all six SPIA pages. The production audit counted 848 published resources and verified all 24 new file checksums and guest download guards. Existing Academy course records and all 34 CBT bindings matched the live baseline. All 25 school-level enrolment settings remain closed.

The local build passed 235 isolated Django tests and the SPIA release smoke test. Visual review covered 156 PDF pages, including 102 slides. The editable PowerPoints passed structural checks. The slide PDFs were exported through LibreOffice.

The six new courses are asset-only. Live verification covered the LMS, private storage and guest access. Signed-in learner downloads, the ParaLearn workspace and native PowerPoint rendering remain unverified. The comprehensive exam remains a private draft for academic review and moderation.

The verified source build was pushed to main as `6fce98e1cab0c3e6a552383df46fbd1df9610d8f`. GitHub Actions could not start because of the account billing lock. [GitHub Actions run](https://github.com/remikeks/project-sweep/actions/runs/46389676482)

[One-page report for Prof. Mina](production_courseware/phase_twenty_nine/SWEEP_Phase_29_Report_Prof_Mina.pdf) · [Release record](production_courseware/phase_twenty_nine/build_summary.json)
