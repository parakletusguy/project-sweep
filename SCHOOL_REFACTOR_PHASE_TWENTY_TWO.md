# Phase 22 Vocational and Technical Skills for Livelihoods

The live baseline confirmed 132 active courses, 664 published resources and 25 closed school-level enrolments. The School of Vocational and Technical Skills for Livelihoods had no courses or CBT bindings to retain. The six available codes SWP-133 through SWP-138 bring the school to its six-course target.

| Code | Course |
| --- | --- |
| SWP-133 | Livelihood Assessment and Vocational Pathway Planning |
| SWP-134 | Foundational Digital and Workplace Skills |
| SWP-135 | Green Skills and Sustainable Livelihood Pathways |
| SWP-136 | Occupational Safety Rights and Inclusive Workplaces |
| SWP-137 | Apprenticeship Employer Partnerships and Placement |
| SWP-138 | Vocational Pathway Portfolio and Practice Assessment |

The courses use the Nigerian Skills Qualifications Framework, UNESCO and ILO vocational guidance, DigComp 3.0, official Nigerian employment and protection sources, open Q1 vocational training research, and IJSDS work on inclusive environmental education. The 18 modules use fictional Aro Creek cases, supervised simulations and evidence-based practice. The 90 formative questions were checked against 1,470 prior stems. [Curriculum map](production_courseware/phase_twenty_two/vts_batch_01/curriculum_alignment.json) · [Evidence register](production_courseware/phase_twenty_two/vts_batch_01/research.py)

Each course includes a 12-point learner guide, a three-page worksheet, an editable PowerPoint and a matching slide PDF. Visual review covered 149 PDF pages, including 97 slides. The editable files passed structural validation and were rendered through LibreOffice. The local build passed all 235 isolated Django tests and a Phase 22 LMS release smoke check.

## ParaLearn assessment and credentials

The [draft exam specification](production_courseware/phase_twenty_two/vts_batch_01/school_exam_specification.json) covers all 18 modules with 40 unbound multiple-choice slots, one short answer per course and two integrated essays. It totals 100 marks. The local private draft holds the written prompts, model answers and rubrics. Written scoring requires human markers, independent moderation and an appeal trail. The proposed 70 percent cut score and 210-minute window require moderation and piloting.

Course badges require a verified course pass. The VTS school certificate requires completion of all six courses, a pass on the verified comprehensive exam and authorised signatures from Founder Prof. Mina Ogbanga and the Head of Learning. The Head of Learning name and signature are pending. VTS school-level enrolment, assessment activation and credential issuance stay closed while those prerequisites are pending. Formal Nigerian trade recognition follows the applicable authorised route.

## Build

Run `scripts/build_vts_source.py`, `scripts/build_vts_six_course_exam.py` and `scripts/build_vts_media.py`. Use the established `vts-2026-11-29` owner-approved material release workflow after verification. Run Django tests with isolated SQLite. The material archive contains the 24 validated learner files and the README.
