# Phase 23 Youth Development and Employability

The 25-school rollout plan places Youth Development and Employability after Vocational and Technical Skills for Livelihoods. The live baseline confirmed 138 active courses, 688 published resources and 25 closed school-level enrolment settings. YDE retained SWP-019 Student Support & Attendance, SWP-020 Behavioral & Emotional Support in Schools and SWP-021 School-Wide Systems & Policy. Each retained course had three modules, eight resources and an existing ParaLearn CBT binding.

| Code | Course |
| --- | --- |
| SWP-139 | Positive Youth Development and Youth Participation |
| SWP-140 | Career Guidance Job Search and Transition Planning |
| SWP-141 | Youth Livelihoods Financial Capability and Inclusion |
| SWP-142 | Mentoring Life Skills and Workplace Readiness |
| SWP-143 | Youth Programme Design and Transition Practicum |

The five additions use UNICEF participation and transferable-skills guidance, ILO career-development guidance, the 2026 ILO and World Bank youth-employment evidence synthesis and Nigerian labour and consumer education sources. The modules appraise a Q1 study from Uganda and IJSDS survey evidence from Rivers State with attention to transferability and who is represented. The 15 modules and 75 formative questions use fictional Omi Junction cases. Question stems were checked against 1,560 earlier items. [Curriculum map](production_courseware/phase_twenty_three/yde_batch_01/curriculum_alignment.json) · [Evidence register](production_courseware/phase_twenty_three/yde_batch_01/research.py)

Each course includes a 12-point learner guide, a three-page practice worksheet, an editable PowerPoint and a matching slide PDF. The learning archive contains the 20 validated files and a README.

## Assessment and recognition

The [draft exam specification](production_courseware/phase_twenty_three/yde_batch_01/school_exam_specification.json) sets out 40 unbound MCQ slots, six short answers and two essays for 100 marks. It covers all eight courses, including the retained student support, behavioural support and school policy courses. The private draft holds the written prompts, model answers and rubrics. Written scoring requires human marking and independent moderation. The proposed 70 percent threshold and 210-minute duration require piloting.

Course badges follow verified completion. The YDE certificate requires all eight courses, the verified comprehensive exam pass and authorised signatures from Founder Prof. Mina Ogbanga and the Head of Learning. The Head of Learning name and signature are pending. YDE school-level enrolment, assessment activation and credential issuance stay closed until their prerequisites are met.

## Build

Run `scripts/build_yde_source.py`, `scripts/build_yde_eight_course_exam.py` with its local private written-items input, and `scripts/build_yde_media.py`. Use isolated SQLite for the Django test suite. The established LMS workflow uses the `yde-2026-11-29` material release. Phase 24 covers Aging, Disability and Inclusive Services. [Continuation checkpoint](production_courseware/phase_twenty_three/next_phase.json)

## Verified release

Phase 23 was approved and published through the production LMS on 29 November 2026. Both academy domains served the 143-course catalogue and all eight YDE pages. Production reported 708 published resources. The 20 new file hashes and guest download guards passed. The three retained courses, including their CBT bindings, and prior LMS records matched the baseline. All 25 school-level enrolment settings remain closed.

The local build passed 235 isolated Django tests and a YDE release smoke test. Visual review covered 131 PDF pages, including 84 slides. Editable PowerPoint files passed structural checks and were rendered through LibreOffice.

The five additions are asset-only. Live verification covered the LMS, private storage and guest access. A signed-in learner download and a fresh ParaLearn workspace check remain outstanding. The comprehensive exam stays private and unbound for academic review.

The verified source build was pushed to main as `28fe5e55326529323f35fd0a2a4e4149818acacc`. GitHub Actions could not start because of the account billing lock. [GitHub Actions run](https://github.com/remikeks/project-sweep/actions/runs/46277779120)

[One-page report for Prof. Mina](production_courseware/phase_twenty_three/SWEEP_Phase_23_Report_Prof_Mina.pdf) · [Release record](production_courseware/phase_twenty_three/build_summary.json)
