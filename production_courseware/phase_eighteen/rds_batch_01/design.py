"""Teaching and review items for research questions, designs and appraisal."""


def build(course, module):
    return course(110, 'Research Questions, Designs and Evidence Appraisal',
                  'Research Questions,\nDesigns and\nEvidence Appraisal',
                  'Frame a decision-ready question, choose a defensible study design and appraise the resulting claim.',
                  [
        module('Frame questions around decisions',
               'Translate a service decision into descriptive, explanatory or comparative questions with documented scope.', """
A research question gives an inquiry a boundary. Begin with the decision and the people who should help define it. At the fictional Naro Access Network, programme staff want to extend advice hours. Service users may care about travel costs or whether they can attend privately. Ask what decision would change if the answers were different. [S104] [S103]

A descriptive question asks how often, among whom or when something occurs. A qualitative question asks how people experience or explain a process. A causal question asks what outcome would have occurred under an alternative action. A service register can describe recorded attendance. It cannot represent neighbours who could not register unless they enter the study through a suitable frame. [S103] [R103]

Define the population, unit, place and time window. A visit is a service contact. A person may have multiple visits. A household may have several members and may need a distinct identifier in a longitudinal study. A question about first-time attendance should define eligibility and the observation window before the first record is counted.

Frame a comparative question using eligibility, the intervention and alternative, the outcome and the time horizon. For the evening pilot, define a meaningful outcome such as attending at least one appointment within 30 days of referral. Specify whether you are studying the offer or actual use of evening appointments. These describe different contrasts and may involve different selection processes. [R103]

Record one question that can be answered with current records and one that requires additional access or feedback data. The IJSDS waterfront case illustrates how context and compound barriers can motivate questions. It cannot estimate attendance at the fictional programme. Co-design the next enquiry with an accessible route for people who cannot attend the service itself. [R107] [S104]
""",
               'Managers have 180 visit records and want to know whether late hours will help unregistered residents.',
               'Write a descriptive question, a qualitative question and one comparative question. Name the unit and a gap in coverage.',
               'Use visits for a current workload question. Recruit outside the register for the access enquiry. Specify eligible people, comparison and time horizon for the outcome question.', """
Define the decision first.|What should a team establish before choosing a method to study whether advice hours should change?|Which decision the evidence needs to inform|Which chart is quickest to produce|Which study has the largest appendix|Which staff member prefers interviews|The decision determines the population, question and level of evidence needed.
Distinguish question types.|Which question is best suited to exploring residents’ experience of booking evening sessions?|How do residents describe the booking process?|What share of appointments are in the evening?|What is the mean duration of each appointment?|How many reminders are delivered weekly?|The wording asks about experience and process.
Name the unit of analysis.|A resident appears in four visit records. Which unit answers a question about the number of people served?|A unique resident within the period|Every recorded appointment|Every reason for the visit|A monthly staff shift|People and contacts count different units.
State the comparison.|To estimate the effect of offering evening slots, which comparison best matches the question?|Offering evening slots versus the usual offer|Comparing different months without defining the offer|Comparing forms with different fonts|Counting the number of available rooms|The two strategies must match the decision.
Check who is missing.|What is the key reach limit of a register that begins after an applicant completes online booking?|It excludes eligible people unable to complete online booking|It necessarily excludes all returning clients|It contains four observations per household|It measures perceived service quality directly|The recruitment or collection frame excludes people before registration.
"""),
        module('Choose designs and bound causal claims',
               'Match a feasible design to a question and identify threats to inference.', """
A cross-sectional design measures conditions within an observation period and can describe patterns among sampled units. A cohort tracks units across time and can establish temporal order when measurement is adequate. A qualitative case study investigates a bounded setting or process. A method should answer the chosen question and respect the rights, resources and burden of the people involved. [S103] [S104]

Random allocation, when ethical and feasible, helps make groups comparable in expectation. A random sample concerns who enters the study and can help describe a target population under the sampling assumptions. These are different operations. Randomly offering appointments to people already registered cannot by itself make those people representative of all residents.

An observational comparison can be useful when assignment is outside the study’s control. Consider confounding when the reason someone receives the intervention also predicts the outcome. Specify what a fair comparison would require. In the TARGET reporting framework, eligibility, assignment strategy and start of follow-up should be clear. Record data gaps and the assumptions that remain after adjustment. [R103]

If the centre expands opening hours while a bus route changes, a simple before-after comparison cannot distinguish the two influences. A comparison centre with similar earlier trends may help, provided definitions, timing and concurrent changes are examined. A longer series can reveal trends or abrupt breaks, but missing periods, seasonality and recording changes can distort the pattern.

Sketch the data timeline before analysis. Mark entry, exposure or offer, outcomes, possible losses and external changes. Document why a more demanding design is feasible or out of reach. If the best available data support description, report observed change and the plausible explanations. A useful descriptive finding can guide a pilot and a stronger later comparison. [S103] [R103]
""",
               'An advice centre opens later in July. A new bus route starts that month and referrals rise.',
               'Draw a timeline and propose a design able to study the change. Mark one assumption and one fallback descriptive claim.',
               'Use comparable pre-periods, outcomes and a credible comparison if available. Without such a comparison, describe the timing and size of change with the competing explanations.', """
Match design to question.|Which design can describe the proportion of sampled clients reporting a barrier during a single observation period?|A cross-sectional survey|A follow-up cohort across three years|A sequential trial emulation with repeated entries|A purely retrospective process interview|A cross-sectional survey measures status in a defined period.
Separate sampling and assignment.|Clinic registrants are randomly offered one of two booking routes. What does the lottery directly change?|The assignment mechanism among registrants|The service catchment boundary|The sampling frame for unregistered neighbours|The number of people in the population|The lottery concerns assignment within the recruited group.
Identify confounding.|Night-shift workers preferentially choose evening slots and their schedules also affect attendance. What is the main threat to a simple comparison?|Work schedule can confound the comparison|Booking time guarantees equal groups|The attendance measure has no denominator|All data must have been fabricated|A factor related to exposure and outcome can generate a misleading association.
Align the timeline.|Which element should an observational comparison define before follow-up starts?|Eligibility and the point at which strategies are compared|The colour of the final report cover|The outcome values missing at publication|The author order for every possible paper|Consistent time zero helps avoid unequal opportunities for outcomes.
Calibrate the claim.|What can a one-site pre-post record support when a concurrent transport change is unmeasured?|An observed change with competing explanations|A transport-adjusted causal estimate|A verified causal effect of hours alone|A representative national effect|The record can describe change while attribution remains uncertain.
"""),
        module('Appraise and communicate evidence',
               'Appraise a claim for fit, bias, precision and transfer, then write a calibrated brief.', """
Start an appraisal with the exact claim and intended decision. Copy the study question into your own notes, identify its unit, design and period, and locate the primary results. Separate direct observations, interpretations and recommendations. A persuasive narrative or an impressive journal ranking does not tell you whether the result answers the question relevant to your service.

Check inclusion and follow-up. A survey of attendees can describe respondents and may describe a wider group if the sample and response support that inference. Readers need enough detail to judge differential coverage, exclusions, loss and outcome measurement. Observational causal studies also need clear comparisons and assumptions. Record the most important uncertainty in one sentence. [R103] [S103]

Look at magnitude and precision together. A large-looking estimate with a wide interval may be compatible with small or meaningful beneficial effects under the model. A narrowly estimated association can remain biased if the comparison is unfair. Appraise practical importance in the service setting and describe the decision implication of an imprecise result. [R105]

Consider transfer separately from study quality. A local case study can explain a process or provide credible hypotheses without giving a population-wide effect estimate. Compare the institutional setting, participants and access conditions with yours. The waterfront study is helpful for generating questions about barriers. Verify which barriers are present with residents and service records for the new decision. [R107]

Write a brief with the finding, data source, scope, major limitation and next action. Invite a colleague and a community representative to review the meaning and wording. Check whether the evidence owner can substantiate each number, where missing people or data may matter, and when the recommendation will be reviewed. Preserve a version and date so later readers can understand the decision. [S103] [S104]
""",
               'A report presents a large improvement among respondents but says little about nonresponse or who could enroll.',
               'Write a five-line evidence brief covering result, scope, uncertainty, transfer and next decision.',
               'Keep the claim within observed respondents, identify coverage and nonresponse, and record what would justify transfer or a further decision.', """
Separate result and recommendation.|Which statement is a recommendation in a report on missed appointments?|Pilot an accessible reminder route next quarter|Thirty of 90 booked clients missed a visit|The reporting period ended in June|The survey included two service sites|A recommendation proposes an action from the evidence.
Inspect selection.|What detail best helps appraise an attendance survey’s coverage?|Who was eligible, approached and ultimately responded|The size of the report’s header|Which office printed the surveys|Whether the team used a blue spreadsheet|These stages reveal which people are represented.
Interpret precision.|A precise estimate comes from a biased comparison. Which judgment is defensible?|High precision can coexist with substantial bias|A narrow interval rules out confounding|Precision confirms successful randomisation|The point estimate proves inclusion|An interval reflects uncertainty under assumptions and does not remove design bias.
Test transfer.|What should a practitioner compare before applying an access finding from a waterfront case to an inland town?|Participants, service context and barriers in both settings|The first author’s citation count alone|The total number of publication pages|The visual similarity of the reports|A transfer judgment depends on relevant setting and population differences.
Set a review action.|What makes an evidence brief actionable when data are incomplete?|A bounded claim, a named follow-up and a decision date|A promise that uncertainty will disappear|A general request for more research|A single percentage without its population|A specific follow-up connects the evidence gap to the decision.
"""),
    ])
