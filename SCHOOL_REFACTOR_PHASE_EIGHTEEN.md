# Phase 18 RDS

The live baseline confirmed 109 active courses, 572 published resources and 25 closed school-level enrolments. RDS had two active courses. SWP-030 is Using Data to Drive Policy Change and SWP-034 is Participatory Research and Practice Innovation. Each had three modules, eight materials and an existing ParaLearn assessment binding.

Six additions bring the curriculum to its eight-course target. The 18 modules use fictional social service data for research design and appraisal, qualitative inquiry, quantitative interpretation, mixed-methods integration, monitoring and evaluation, and data stewardship. The 90 review questions were checked against 1,125 earlier stems.

The curriculum uses open Q1 methodological research on thematic analysis, causal reporting and statistical interpretation. It also draws on Nigerian data protection rules, a 2026 IJSDS case study and the CDC 2024 and OECD evaluation frameworks. The curriculum map records the benchmark coverage and evidence choices. [Curriculum map](production_courseware/phase_eighteen/rds_batch_01/curriculum_alignment.json) · [Evidence register](production_courseware/phase_eighteen/rds_batch_01/research.py)

Each addition includes a 12-point learner-guide PDF, a three-page practice worksheet PDF, an editable PowerPoint and its matching slide PDF. The draft ParaLearn school exam covers all eight courses with 40 multiple-choice slots, six short answers and two essays. Verified CBT passes are required for new course badges. Certification also requires the final exam, human marking and independent moderation, and authorised signatures from the Head of Learning and Founder Prof. Mina Ogbanga.

Rebuild with scripts/build_rds_source.py, scripts/build_rds_eight_course_exam.py and scripts/build_rds_media.py. Use an isolated SQLite database for local tests. The release workflow verifies staged resources in private storage and compares existing records before and after publication.

Phase 19 is Leadership, Management and Institutional Development. [Continuation checkpoint](production_courseware/phase_eighteen/next_phase.json)

## Verified release

Phase 18 was approved and published through the production LMS on 28 November 2026. Both academy domains served the 115-course catalogue. Production checks confirmed all eight RDS courses, 596 published resources, all 24 new file hashes and all 24 guest download redirects. The two retained CBT bindings matched their baseline records. A fresh check inside ParaLearn requires an active workspace credential.

All 232 isolated Django tests passed. The build reviewed 155 PDF pages, including 100 slides. The editable PowerPoints were structurally validated and visually checked through their rendered slide PDFs.

The source build was pushed to SWEEP main as 4ab639d6ac52723e44882871c92067e798b281bc. GitHub Actions could not start because of an account billing lock. [GitHub Actions run](https://github.com/remikeks/project-sweep/actions/runs/46195849465)

[One-page report for Prof. Mina](production_courseware/phase_eighteen/SWEEP_Phase_18_Report_Prof_Mina.pdf) · [Release record](production_courseware/phase_eighteen/build_summary.json)
