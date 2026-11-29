# Phase 19 LMI

The live baseline confirmed 115 active courses, 596 published resources and 25 closed school-level enrolments. LMI retained SWP-033, Leadership Supervision and Programme Management, with three modules, eight resources and its existing CBT binding. The live binding matched the archived ParaLearn exam and the prior submitted 15-question synthetic result.

Seven additions bring the school to its eight-course target. The 21 modules cover strategy, workforce wellbeing, finance and controls, board governance, quality improvement, equitable partnerships and an institutional development practicum. The fictional Aro Bridge service connects the cases across courses. The 105 review questions were checked against 1,215 earlier stems.

The curriculum benchmarks the University of Michigan Management and Leadership pathway and Boston University Macro Social Work Practice. It applies Q1 open access evidence on organisational readiness and work-level wellbeing, Nigerian IJSDS scholarship, and current professional and official guidance. [Curriculum map](production_courseware/phase_nineteen/lmi_batch_01/curriculum_alignment.json) · [Evidence register](production_courseware/phase_nineteen/lmi_batch_01/research.py)

Each addition includes a 12-point learner-guide PDF, a three-page worksheet PDF, an editable PowerPoint and its matching slide PDF. The draft ParaLearn exam covers eight courses with 40 multiple-choice slots, six short answers and two essays. Verified CBT passes are required for badges. School certification requires the final exam, human marking and independent moderation, and authorised signatures from the Head of Learning and Founder Prof. Mina Ogbanga.

Rebuild with scripts/build_lmi_source.py, scripts/build_lmi_eight_course_exam.py and scripts/build_lmi_media.py. Use an isolated SQLite database for local tests. The release workflow verifies private storage file checksums and compares existing records before and after publication.

Phase 20 covers Fundraising, Grants and Resource Mobilization. [Continuation checkpoint](production_courseware/phase_nineteen/next_phase.json)
