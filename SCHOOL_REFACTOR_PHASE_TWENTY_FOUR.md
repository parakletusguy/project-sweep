# Phase 24 Aging Disability and Inclusive Services

The Phase 23 checkpoint and 25-school rollout plan identify Aging, Disability and Inclusive Services as the next school. The live baseline confirmed 143 active courses, 708 published resources and 25 closed school-level enrolment settings. ADI retained SWP-010 Aging in Place & Independent Living, SWP-011 Dementia Care & Caregiver Support and SWP-012 Elder Abuse Prevention & Long-Term Care Advocacy. Each retained course had three modules, eight resources and an existing ParaLearn CBT binding.

| Code | Course |
| --- | --- |
| SWP-144 | Disability Rights and the Social Model |
| SWP-145 | Accessible Services Assistive Technology and Inclusion |
| SWP-146 | Person Centred Integrated Care and Service Coordination |
| SWP-147 | Caregiver Support Safeguarding and Social Participation |
| SWP-148 | Inclusive Service Planning Practicum |

The five additions use the disability rights convention, Nigeria’s accessibility regulations, WCAG 2.2, the WHO ICOPE handbook second edition, and open Nigerian ageing and caregiver research. The 15 modules use fictional Ajala Ward cases to connect rights and access to multidisciplinary care, safeguarding and chosen social participation. The 75 formative questions were checked against 1,635 earlier stems. [Curriculum map](production_courseware/phase_twenty_four/adi_batch_01/curriculum_alignment.json) · [Evidence register](production_courseware/phase_twenty_four/adi_batch_01/research.py)

Each course includes a 12-point learner guide, a three-page worksheet, an editable PowerPoint and a slide PDF exported from that deck. The learning archive contains the 20 verified files and a README.

## Assessment and recognition

The [draft exam specification](production_courseware/phase_twenty_four/adi_batch_01/school_exam_specification.json) covers all eight courses with 40 unbound MCQ slots, six short answers and two integrated essays for 100 marks. The written prompts, model answers and rubrics are in the private draft. Written scoring requires human marking, independent moderation and an appeal trail. The proposed 70 percent threshold and 210-minute duration require piloting.

Course badges follow verified course completion. The ADI school certificate requires completion of all eight courses, a verified exam pass and authorised signatures from Founder Prof. Mina Ogbanga and the Head of Learning. The Head of Learning name and signature are pending. ADI school-level enrolment, activation of the new assessments and credential issuance stay closed until their prerequisites are met.

## Build

Run `scripts/build_adi_source.py`, `scripts/build_adi_eight_course_exam.py` with its local private written-items input, and `scripts/build_adi_media.py`. Run the Django test suite with isolated SQLite. The established LMS workflow uses the `adi-2026-11-29` material release. [Phase 25 checkpoint for Global Partnerships, Ethics and Professional Standards](production_courseware/phase_twenty_four/next_phase.json)

## Verified release

Phase 24 was approved and published through the production LMS on 29 November 2026. Both academy domains served the 148-course catalogue and all eight ADI pages. Production reported 728 published resources. All 20 new file checksums and guest download guards passed. The three retained courses and their CBT bindings matched the live baseline. All 25 school-level enrolment settings remain closed.

The local build passed 235 isolated Django tests and an ADI release smoke test. Visual review covered 130 PDF pages, including 84 slides. The editable PowerPoints passed structural checks and were exported through LibreOffice.

The five additions are asset-only. Live verification covered the LMS, private storage and guest access. Signed-in learner downloads and the ParaLearn workspace remain unverified. The comprehensive exam stays private and unbound for academic review.

The verified source build was pushed to main as `5c54c623f6d372d1eb990c1d82881e45a0c86c0b`. GitHub Actions could not start because of the account billing lock. [GitHub Actions run](https://github.com/remikeks/project-sweep/actions/runs/46281248127)

[One-page report for Prof. Mina](production_courseware/phase_twenty_four/SWEEP_Phase_24_Report_Prof_Mina.pdf) · [Release record](production_courseware/phase_twenty_four/build_summary.json)
