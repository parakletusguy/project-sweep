# Phase 19 LMI

The live baseline confirmed 115 active courses, 596 published resources and 25 closed school-level enrolments. LMI retained SWP-033, Leadership Supervision and Programme Management, with three modules, eight resources and its existing CBT binding. The live binding matched the archived ParaLearn exam and the prior submitted 15-question synthetic result.

Seven additions bring the school to its eight-course target. The 21 modules cover strategy, workforce wellbeing, finance and controls, board governance, quality improvement, equitable partnerships and an institutional development practicum. The fictional Aro Bridge service connects the cases across courses. The 105 review questions were checked against 1,215 earlier stems.

The curriculum benchmarks the University of Michigan Management and Leadership pathway and Boston University Macro Social Work Practice. It applies Q1 open access evidence on organisational readiness and work-level wellbeing, Nigerian IJSDS scholarship, and current professional and official guidance. [Curriculum map](production_courseware/phase_nineteen/lmi_batch_01/curriculum_alignment.json) · [Evidence register](production_courseware/phase_nineteen/lmi_batch_01/research.py)

Each addition includes a 12-point learner-guide PDF, a three-page worksheet PDF, an editable PowerPoint and its matching slide PDF. The draft ParaLearn exam covers eight courses with 40 multiple-choice slots, six short answers and two essays. Verified CBT passes are required for badges. School certification requires the final exam, human marking and independent moderation, and authorised signatures from the Head of Learning and Founder Prof. Mina Ogbanga.

Rebuild with scripts/build_lmi_source.py, scripts/build_lmi_eight_course_exam.py and scripts/build_lmi_media.py. Use an isolated SQLite database for local tests. The release workflow verifies private storage file checksums and compares existing records before and after publication.

Phase 20 covers Fundraising, Grants and Resource Mobilization. [Continuation checkpoint](production_courseware/phase_nineteen/next_phase.json)

## Verified release

Phase 19 was approved and published through the production LMS on 29 November 2026. Both academy domains served the 122-course catalogue. Production checks confirmed all eight LMI course pages, 624 published resources, 28 file hashes and every new guest download redirect. The live SWP-033 binding matched the baseline and the archived submitted 15-question provider test. Current workspace-level ParaLearn verification requires active provider access.

All 233 isolated Django tests passed. Visual quality assurance covered 173 rendered PDF pages, including 113 slides. PowerPoint decks passed structural checks and their rendered slide PDFs were reviewed.

The source build was pushed to SWEEP main as 8a48600a906cd2fdcf6264f15918a57de628de11. GitHub Actions could not start because of an account billing lock. [GitHub Actions run](https://github.com/remikeks/project-sweep/actions/runs/46224958919)

[One-page report for Prof. Mina](production_courseware/phase_nineteen/SWEEP_Phase_19_Report_Prof_Mina.pdf) · [Release record](production_courseware/phase_nineteen/build_summary.json)
