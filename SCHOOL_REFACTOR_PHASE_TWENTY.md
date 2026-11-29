# Phase 20 FGR

The live baseline confirmed 122 active courses, 624 published resources and 25 closed school-level enrolments. FGR had no existing courses and its approved target was six.

The six additions, SWP-123 through SWP-128, cover ethical fundraising, donor stewardship, grant proposals and budgets, award compliance, responsible digital appeals and an applied proposal practicum. The 18 modules use fictional Koru Access Trust scenarios. The 90 review questions were checked against 1,320 earlier stems.

The curriculum benchmarks the University of Michigan SW663 Fundraising and Grant Writing course and Boston University Macro Social Work Practice. Materials draw on open Q1 giving research, Nigerian IJSDS context, Nigerian data protection guidance, and professional sources on grant controls and ethical communications. [Curriculum map](production_courseware/phase_twenty/fgr_batch_01/curriculum_alignment.json) · [Evidence register](production_courseware/phase_twenty/fgr_batch_01/research.py)

Each course includes a 12-point learner-guide PDF, a three-page practice worksheet, an editable PowerPoint and its matching slide PDF. The draft ParaLearn school exam covers all six courses with 40 multiple-choice slots, six short answers and two essays. Badge and certification activation require verified course assessments and the verified final exam with moderated written marking and the authorised Head of Learning and Founder signatures.

Rebuild with scripts/build_fgr_source.py, scripts/build_fgr_six_course_exam.py and scripts/build_fgr_media.py. Run local tests against isolated SQLite. The production workflow uploads materials to private storage and checks earlier records before and after release.

Phase 21 covers Advocacy, Human Rights and Legal Literacy. [Continuation checkpoint](production_courseware/phase_twenty/next_phase.json)

## Verified release

Phase 20 was approved and published through the production LMS on 29 November 2026. Both academy domains served the 128-course catalogue. Production checks confirmed six FGR pages, 648 published resources, all 24 new file hashes and all 24 guest download redirects. Earlier content, CBTs and credential records matched the baseline.

All 234 isolated tests passed. The media review covered 161 PDF pages including 104 slide pages. Editable PowerPoints passed structural checks and their rendered slide PDFs were reviewed. The FGR build now allows up to six minutes per slide PDF export after an export timed out at the renderer’s standard limit.

The source build was pushed to SWEEP main as ac16804421e3c8a628591a09dc04b0deb9aaf1cc. GitHub Actions could not start because of an account billing lock. [GitHub Actions run](https://github.com/remikeks/project-sweep/actions/runs/46227990077)

[One-page report for Prof. Mina](production_courseware/phase_twenty/SWEEP_Phase_20_Report_Prof_Mina.pdf) · [Release record](production_courseware/phase_twenty/build_summary.json)
