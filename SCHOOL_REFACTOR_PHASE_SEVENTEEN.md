# Phase 17 HDR

The live baseline verified three active HDR courses, with three modules and eight resources each and existing CBT bindings. They are SWP-025 Disaster Preparedness & Response Planning, SWP-026 Psychological First Aid and SWP-027 Long-Term Disaster Recovery Support. At baseline the academy had 104 active courses, 552 published resources and 25 closed school-level enrolments.

The five additions, SWP-105 through SWP-109, bring HDR to its eight-course target. The lessons apply humanitarian principles and quality standards, multi-sector needs assessment and inclusive response, safeguarding and accountability, coordination and referral, and a tabletop simulation. The original fictional Okele Reach scenarios use 15 modules, 15 practice activities and 75 review MCQs checked against 1,050 earlier question stems.

The [curriculum map](production_courseware/phase_seventeen/hdr_batch_01/curriculum_alignment.json) benchmarks topic coverage against Fordham University’s Humanitarian Studies course outlines. The [evidence register](production_courseware/phase_seventeen/hdr_batch_01/research.py) identifies the 2024 Core Humanitarian Standard, Sphere and UN humanitarian frameworks. It includes two open Q1 journal articles on assessment and coordination and IJSDS context for Nigerian waterfront communities.

Each addition includes a 12-point learner-guide PDF, a three-page practice worksheet PDF, an editable PowerPoint and a matching slide PDF. The draft ParaLearn school exam spans all eight courses with 40 unbound MCQ slots, six short answers and two integrated essays for 100 marks. New graded assignments need unpublished questions and verified ParaLearn bindings. School certification requires all courses, the final mixed exam, human marking and independent moderation, and authorised signatures from the Head of Learning and Founder Prof. Mina Ogbanga.

Rebuild with `scripts/build_hdr_source.py`, `scripts/build_hdr_eight_course_exam.py` and `scripts/build_hdr_media.py`. Set an isolated SQLite database for local tests because the default connection is live. The scoped release workflow compares existing records and verifies private file hashes before publication. LMS copies use the academy’s authenticated download controls.

Phase 18 is RDS, with an eight-course target. See the [continuation checkpoint](production_courseware/phase_seventeen/next_phase.json).

## Verified release

Phase 17 was approved and published through the production LMS on 28 November 2026. Both academy domains returned the 109-course catalogue. Live verification confirmed eight HDR courses, 572 published resources, all 20 new file hashes and all 20 guest download redirects. The original HDR courses and their CBT bindings passed before-and-after checks. All 231 isolated Django tests passed. Editable PowerPoint files were checked structurally and through their rendered slide PDFs.

The source build was pushed to SWEEP main as `6c59f799e33718c7ca1a93ce910505f9a5c5d9dd`. GitHub Actions could not start because the account was billing-locked. The direct Vercel production build could not reach the management API. The verified live LMS release is available on [sweepacademy.org](https://sweepacademy.org/courses/) and [www.sweepacademy.org](https://www.sweepacademy.org/courses/).

See the [one-page report for Prof. Mina](production_courseware/phase_seventeen/SWEEP_Phase_17_Report_Prof_Mina.pdf) and the [release record](production_courseware/phase_seventeen/build_summary.json).
