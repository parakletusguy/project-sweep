"""Teaching and review items for monitoring, evaluation and learning."""


def build(course, module):
    return course(114, 'Monitoring, Evaluation and Learning Systems',
                  'Monitoring,\nEvaluation and\nLearning Systems',
                  'Build an evaluation and learning plan with a theory of change, defined indicators and review decisions.',
                  [
        module('Build a testable theory of change',
               'Map how service activities could contribute to valued outcomes and state the assumptions to test.', """
A theory of change makes the reasoning behind a programme visible. Begin with the problem and desired change as defined with people affected. The fictional Naro Access Network wants more referrals to lead to a useful advice session. Residents may value help before a deadline above the total number of booking messages. Ask who might face different barriers and how the programme could change them. [S103] [S104]

A programme logic model connects resources, activities, immediate products and expected outcomes. A coordinator and translation budget are inputs. Calling clients and arranging a private appointment are activities. The number of calls made is an output. Receiving advice in time to act is an outcome. State how the changes would happen and over what period. [S103]

For each link write an assumption. Reminders can help only if they reach the intended person through a safe channel. An appointment offer may improve access if seats, language support and transport are available. A causal chain can also have unwanted consequences. A reminder on a shared handset may reveal service use. Document this risk and test alternatives. [S104]

An evaluability check asks whether the programme's aims and mechanisms are coherent, the activities are stable enough, meaningful data can be collected safely and a decision maker will use the answer. Use OECD criteria selectively. An evaluation of whether the service meets emerging needs concerns relevance. Continuity of benefits can be examined as sustainability. Other criteria can be added when the decision warrants them. [S107]

Invite programme staff and affected groups to assess the proposed logic. Ask whom the current framing overlooks, when a link may fail and what would change the response. Record disagreement and changes as the programme develops. A theory of change is a documented starting point for inquiry. Evidence tests its assumptions over time. [S103] [S107]
""",
               'A funder wants to report total reminders sent as the effect of a referral support programme.',
               'Map one input, activity, output and outcome. Identify one mechanism, risk and test.',
               'Separate reminders delivered from timely advice received. Test whether recipients can safely respond and viable appointments are available.', """
Start with a valued outcome.|What is a meaningful outcome for an advice referral programme?|Eligible people receive useful advice before their deadline|The team sent sixty text messages|The project hired one coordinator|A meeting agenda was printed|An outcome is a change valued by the people the programme serves.
Recognise an output.|Which item is an output in a call-and-referral logic model?|Calls successfully made during the month|Long-term stability of clients’ housing|A budget for phone service|Confidence in a causal effect|An output is an immediate product of an activity.
Test a mechanism.|What assumption links a reminder to an increased chance of attending?|The reminder reaches the client through a usable and private channel|All messages have the same tone|The funder's annual report has an illustration|Every client reads the same publication|A reminder can influence attendance only if relevant recipients can use it.
Check evaluability.|What should be checked before commissioning a full outcome evaluation?|Whether the aims, data and decision use are clear and viable|Whether results can be written before data collection|Whether every result will support expansion|Whether an unrelated project was similarly branded|Evaluability depends on a coherent programme and usable evidence.
Choose relevant criteria.|A team wants to assess whether support responds to urgent client priorities. Which OECD criterion is most directly engaged?|Relevance|Sustainability|Efficiency alone|A confidence level|Relevance addresses fit with needs and priorities.
"""),
        module('Specify and quality-check indicators',
               'Define an indicator with transparent numerator, denominator, source, reporting cadence and checks.', """
An indicator translates a service concept into an observable measure. Write a reference sheet with purpose, population, numerator, denominator, qualifying event, time window, data source, disaggregation, collection cadence and named owner. For timely completion, count unique eligible referrals completed within 30 days and divide by the eligible cohort with the observation opportunity defined in advance. [S103]

Use measures at each stage. Outputs might track contacts delivered and interpreters arranged. Outcomes might track timely advice and the usefulness of next steps. Add measures of missing follow-up and accessibility where they could affect interpretation. If the outcome is unknown, record that status and explain how it affects any reported proportion. [S103] [R105]

Record a baseline and target before reviewing change. The baseline should use comparable definitions and periods. A change from 12 completions out of 24 to 18 out of 36 is a higher count with the same rate. If the definition changes, compare only periods that can be recomputed consistently or show a clear break. A target informs a decision and is distinct from an observed result.

Test quality for completeness, accuracy, consistency and timeliness. Take a protected sample of source records and reproduce the qualifying event from the reference definition. Check whether sites record the same event and report any unresolved differences. Use an accessible feedback process for staff and clients to flag omissions. Document the correction and its date. [S103]

Disaggregate when it helps understand unequal access and disclosure risk can be controlled. Small cross-tabulations can identify people or lead to unstable estimates. Apply a context-specific disclosure review before release. Give decision makers useful summaries that preserve privacy. Avoid allowing a single target to create incentives to drop complicated referrals or redefine incomplete episodes. [S105] [S106]
""",
               'Completions rise from 12 of 24 to 18 of 36. One site counts scheduled appointments and another counts advice delivered.',
               'Write an indicator definition and decide whether the two rates justify a comparative claim.',
               'Both reported rates are 50 percent. Reconcile their event definitions and observation windows before comparison, then report the rate and its counts.', """
Define the event.|What is required when counting timely advice referrals?|A qualifying advice event, eligible cohort and observation window|A single annual target and no outcome definition|An estimated number of visits from memory|The highest monthly count regardless of eligibility|An indicator needs an operational definition and a denominator.
Preserve counts and rates.|Completion rises from 12 of 24 to 18 of 36. What changed?|The count rose and the observed rate stayed at 50 percent|The rate rose by six points|The rate doubled|The rate fell to one-third|Both fractions are one-half even though the numerator grew.
Audit comparability.|How should an indicator owner handle two sites recording different events as completion?|Reconcile and test a common qualifying event before comparing the sites|Combine both rates without qualification|Use the higher rate as a universal target|Ignore event meaning after export|Comparable outcomes require consistent definitions and checks.
Record missing outcomes.|What should accompany a reported completion proportion when follow-up is incomplete?|The number with unknown status and how it was handled|An assurance that all unobserved clients failed|An unlabelled replacement with zero|Only the desired final percentage|The audience needs to understand missingness and the denominator.
Check disclosure risk.|What is an appropriate step before publishing a small cell linked to a rare service need?|Review whether combination or suppression is needed to protect people|Publish all cells because rows lack names|Release full source records for transparency|Round a percentage while keeping exact identifiable counts|Rare cells and local knowledge can disclose identities.
"""),
        module('Use evaluation findings in decisions',
               'Choose an evaluation design, examine alternative explanations and close a learning loop.', """
Routine monitoring describes what is happening over time. A process evaluation asks how delivery worked or why it differed. An outcome evaluation examines whether valued changes occurred. When the decision requires attribution, choose a design that credibly addresses what would have happened otherwise. Other evaluation questions can be answered adequately with implementation records, purposeful accounts and interpretive comparisons. [S103] [R103]

Use a learning question and decision date. For instance, after three months of a pilot, managers want to decide whether to retain private callbacks. Define measures of safety, reach and completed advice beforehand. Identify people who may experience effects differently and specify how they will help interpret results. A late, inaccessible reporting process may fail even when data are substantial. [S103] [S104]

Check rival explanations. Suppose completion improves following callbacks while the programme also hires an interpreter and changes referral eligibility. Document both changes. A timing chart, a suitable comparison site and participant accounts can help test different mechanisms. A causal judgment needs a credible comparison and assumptions, whereas a contribution statement can be bounded to observed mechanisms and corroborating evidence. [R103] [R106]

Discuss evidence with affected groups, local partners and programme owners. Agree which changes can start with available evidence, which require verification and who can approve them. Pair every action with an owner, due date and observable check. If a recommendation is overruled, document the rationale and inform those who contributed where feasible. [S103] [S107]

Close the learning loop by checking whether the change was made and who benefited. Keep the record of methods, findings, decision, follow-up and accessible feedback. Review any harms, unintended effects or uneven reach. A dashboard can support this cycle, but learning requires deliberate follow-through and reuse of evidence when the programme changes again. [S103] [S107]
""",
               'Callbacks start in the same month as expanded translation and a change in eligibility. Advice completions improve.',
               'Choose a process question, one rival explanation and a review action with an owner and evidence check.',
               'Test how callbacks were used and whether translation and eligibility explain some changes. Record an owner to compare timeline and source records before attribution.', """
Distinguish process from outcome.|Which question is best suited to process evaluation of private callbacks?|How did staff offer and deliver callbacks across sites?|What proportion of all eligible people received useful advice?|What is the effect of the pilot relative to usual care?|Did the population’s average income rise over five years?|Process evaluation examines implementation.
Choose a causal comparison.|What does an evaluation need to justify attributing a change to a service?|A credible account of what would have happened without the service change|A higher count after the service started|A favourable slide from programme leaders|Agreement among all authors regardless of design|Attribution requires a defensible counterfactual or comparison under assumptions.
Check concurrent changes.|What should evaluators do when callbacks and expanded translation begin together?|Consider both as plausible contributors and examine evidence on each|Attribute all improvement to the newest activity|Treat change dates as unimportant|Remove the interpreter from programme history|Concurrent changes can explain all or part of the observed difference.
Assign the review action.|What makes an evaluation recommendation traceable to a service decision?|A named owner, action, date and verifiable outcome|Publication in a long report alone|A suggestion without any time limit|A claim that all readers agree|Owners and checks let people verify follow-through.
Close the learning loop.|After managers adopt a recommendation, what is the next learning step?|Check whether it was implemented, who benefited and what changed|Archive the report without further enquiry|Repeat the original recommendation forever|Replace the evidence with a success story|Follow-up establishes what implementation achieved and what remains.
"""),
    ])
