# Phase 21 AHR

The live baseline confirmed 128 active courses, 648 published resources and 25 closed school-level enrolments. The four AHR courses SWP-022, SWP-023, SWP-024 and SWP-029 each had three modules, eight resources and a ParaLearn CBT binding.

The four additions SWP-129 through SWP-132 bring the school to its eight-course target. The 12 modules use fictional Keta Reach cases to teach rights instruments and legal literacy, legal aid referrals, community campaigns and a strategic advocacy practicum. The 60 review questions were checked against 1,410 earlier stems.

The curriculum uses Nigerian and international primary rights sources, Nigerian justice research and IJSDS context, and open Q1 evidence about citizen engagement and community monitoring. [Curriculum map](production_courseware/phase_twenty_one/ahr_batch_01/curriculum_alignment.json) · [Evidence register](production_courseware/phase_twenty_one/ahr_batch_01/research.py)

Each addition includes a 12-point guide, a three-page practice worksheet, an editable PowerPoint and a matching slide PDF. The draft ParaLearn exam covers all eight courses with 40 multiple-choice slots, six short answers and two essays. Course badges require verified CBT passes. School certification requires all courses, the final exam, moderated written marking and authorised Head of Learning and Founder signatures.

Rebuild with scripts/build_ahr_source.py, scripts/build_ahr_eight_course_exam.py and scripts/build_ahr_media.py. Run local tests with isolated SQLite. Phase 22 covers Vocational and Technical Skills for Livelihoods. [Continuation checkpoint](production_courseware/phase_twenty_one/next_phase.json)

## Verified release

Phase 21 was approved and published through the production LMS on 29 November 2026. Both academy domains served the 132-course catalogue. Live checks confirmed eight AHR pages, 664 published resources, 16 new file checksums and every new guest download redirect. The retained courses and existing CBT bindings matched the live baseline. A provider-side check requires active ParaLearn workspace access.

All 235 isolated tests passed. Visual review covered 106 PDF pages, including 70 slides. Editable PowerPoints passed structural checks and their rendered slide PDFs were reviewed.

The source build was pushed to SWEEP main as ccea395544f30e6563d17aa945a5062c1ea9fc27. GitHub Actions could not start because of the account billing lock. [GitHub Actions run](https://github.com/remikeks/project-sweep/actions/runs/46230143609)

[One-page report for Prof. Mina](production_courseware/phase_twenty_one/SWEEP_Phase_21_Report_Prof_Mina.pdf) · [Release record](production_courseware/phase_twenty_one/build_summary.json)
