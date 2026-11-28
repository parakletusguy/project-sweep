"""Teaching and review items for quantitative methods and interpretation."""


def build(course, module):
    return course(112, 'Quantitative Methods, Statistics and Interpretation',
                  'Quantitative Methods,\nStatistics and\nInterpretation',
                  'Calculate and interpret descriptive measures and effect estimates from synthetic service data.',
                  [
        module('Define variables and inspect data quality',
               'Specify administrative variables, identify coverage problems and compute valid proportions.', """
Build a data dictionary before calculating results for the fictional Naro Access Network. For each field define its unit, source, time window, accepted values and meaning when blank. An appointment date can help compute waiting time. A missed referral may mean the system recorded a no-show, the service never had capacity or a record could not be joined. Those situations require different action. [S103]

For a proportion, count qualifying units in the numerator and eligible observed units in the denominator. Report the counts as well as the percentage. If 18 of 30 people with known follow-up completed a referral, 18 divided by 30 is 60 percent among known cases. If 10 additional referred people lack follow-up, the overall rate remains uncertain. Label the denominator and missing count.

Distinguish duplicates from valid repeated events. A repeated programme identifier can mean the same person attended two sessions. Count distinct people for reach and retain session records for workload. Track the linkage rule, repeated observations and unresolved identifiers. A change in the case-management software may change what counts as a completed referral without changing the underlying service. [S103]

Design missingness checks around plausible causes. If people with unreliable phones are less likely to be reached, a complete-case summary may misrepresent access. Compare known characteristics of observed and unobserved cases without exposing small cells. Do not recode missing as failure unless the measure and collection process support that rule. Show alternative assumptions where readers need a range. [R105] [S105]

Consider how cases enter the dataset. Probability sampling with adequate coverage supports a different inference than a link circulated to service users. A large convenience sample can be analysed descriptively, with clear sampling limits. Keep a record of data checks and invite an independent reviewer to reproduce one calculation from the dictionary and synthetic file. [S103]
""",
               'Of 40 referred people, 18 completed a referral, 12 did not complete and 10 have unknown follow-up.',
               'Calculate the observed-case completion rate. Report all counts and state the effect of unresolved follow-up.',
               'The observed rate is 18 of 30, or 60 percent. Overall completion could range from 45 to 70 percent under the two extreme scenarios for missing outcomes.', """
Set a data dictionary.|What should accompany a variable named completed_referral in a data dictionary?|A qualifying event, unit, time window and missing-value rule|Only the name of its author|Its location in a coloured workbook|A presumed value for every blank entry|A definition gives the variable a reproducible meaning.
Choose a denominator.|Eighteen of 30 referrals with known results were completed and ten results were unavailable. What is the observed-case rate?|60 percent|45 percent|70 percent|75 percent|Divide 18 by 30 for observed cases.
Keep people and visits distinct.|Three visits share an identifier that is verified to belong to one person. How should a reach count record them?|One unique person|Three people|No people because the ID repeated|Two unique people|Reach counts unique people while workload can count visits.
Interrogate missingness.|Which observation raises concern that complete cases overstate referral access?|Follow-up is missing more often for clients with unreliable phones|Records are sorted in date order|Every row has an internal key|The spreadsheet displays dates in ISO format|A cause of non-observation related to access can bias the observed rate.
Name sampling limitations.|What can a large opt-in web form safely summarise on its own?|Responses among the people who completed it|A guaranteed unbiased town-wide rate|The result of random assignment|Coverage of households without internet|Sample size cannot supply a probability design or fix coverage.
"""),
        module('Summarise distributions and compare groups',
               'Choose suitable summaries and distinguish percentage points from relative differences.', """
Start by understanding the distribution of a quantity, not just its average. If synthetic waiting times are 2, 3, 4, 4 and 22 days, the median is 4 and the mean is 7. The longest wait affects the mean more strongly. Report a useful spread measure, show the distribution where possible and explain which aspect matters to users. The long wait may warrant service follow-up even when typical waits are short. [S103]

For binary outcomes, compare risks using counts and denominators. If 24 of 40 users complete a referral at Site A and 18 of 40 at Site B, the observed risks are 60 and 45 percent. The absolute difference is 15 percentage points. The risk ratio is 0.60 divided by 0.45, about 1.33. The relative difference is about 33 percent compared with B. These expressions serve different communication purposes. [R105]

Check who is compared. One site may take more complex cases or have different transport options. An unadjusted difference can reflect who enters as well as what staff do. Examine meaningful strata and their counts, pre-existing risks and measuring practice before interpreting group differences. A pooled rate can mask subgroup patterns if the groups have different mixes.

Use accessible graphics. A bar chart for proportions should generally start at zero. Use direct labels where space permits, provide units and annotate large or sparse differences, and give a short text alternative. Avoid using colour alone to communicate which series a reader should follow. Show percentages alongside counts where small denominators could exaggerate apparent trends. [S103]

Create a reproducible worksheet with frozen input, cell formulas and notes. Test a boundary case, such as no eligible records. Mark that rate as undefined. Protect cells that would expose individuals when shared. Report the version of the data used and the question each number answers. [S105] [S103]
""",
               'Site A reports 24 of 40 completions. Site B reports 18 of 40. Sites serve different client mixes.',
               'Calculate the two risks, percentage-point difference and risk ratio. Draft a descriptive chart caption.',
               'Report 60 versus 45 percent, a 15-point gap and a risk ratio near 1.33. Name the observed samples and avoid interpreting the difference as site effectiveness.', """
Match centre to distribution.|For the ordered waiting times 2, 3, 4, 4 and 22 days, what is the median?|4 days|7 days|22 days|5 days|The third value is the midpoint of five observations.
Calculate absolute difference.|How should a change from 45 percent to 60 percent be stated in absolute terms?|15 percentage points|15 percent relative|33 percentage points|1.33 percentage points|Subtract the two proportions and express the gap in points.
Calculate relative comparison.|What is Site A’s risk ratio relative to Site B if their risks are 0.60 and 0.45?|About 1.33|0.15|About 0.33|1.60|Divide A’s risk by B’s risk.
Check group comparability.|What does comparing sites with different case mixes require before judging performance?|Check relevant baseline differences and outcomes within defensible strata|Assume both sites receive interchangeable cases|Strip case descriptions from the statistical plan|Conclude that every subgroup shares the overall gap|Different baseline mixes can affect pooled rates.
Handle zero denominators.|An outreach team has zero eligible referrals this week. How should its completion proportion be recorded?|Undefined for that week|Zero percent with proven poor service|One hundred percent by convention|The average rate of other teams|A proportion has no defined value when its denominator is zero.
"""),
        module('Interpret estimates and uncertainty',
               'Explain confidence intervals, practical importance and the limits of adjusted associations.', """
An estimate summarises what a dataset suggests under a design and analysis. A confidence interval describes the precision of an estimation procedure. Across repeated samples under the model, a correctly constructed 95 percent interval procedure would include the fixed value about 95 percent of the time. A single realised interval is best discussed as a range of values relatively compatible with the data and assumptions. [R105]

Suppose a synthetic pilot estimates a 10 percentage-point increase in completion, with a 95 percent interval from negative 2 to positive 22 points. The interval includes no difference and increases a manager might consider meaningful. The honest decision statement recognises both possibilities, the studied population and the assumptions. A binary threshold cannot reveal which practical improvements remain plausible. [R105]

A p value is the probability, under the specified hypothesis and model assumptions, of a test statistic at least as extreme as the one observed, using the chosen test. It is not the probability that the hypothesis is true. A small p value need not mean an important effect. A large value does not establish equivalence. A planned meaningful difference and an interval are useful for interpreting decisions. [R105]

In regression, name the outcome, model, comparison, adjustment variables and missing-data handling. An adjusted estimate addresses measured covariates as represented in the analysis. It may still reflect unmeasured confounding, poor measurement or unsuitable model assumptions. For clustered participants, standard errors need to reflect relevant dependence. Consider alternative specifications and report how the result changes. [R103] [R105]

Write a result with estimate, uncertainty, population, period and an appropriate claim verb. Separate planned analyses from exploratory subsets. Record analysis changes and explain what evidence would resolve the material uncertainty. Communicate with the people affected before setting a threshold for action, especially when the average effect could conceal uneven access. [S108] [S104]
""",
               'A pilot estimates a 10-point increase in completion, with a 95 percent interval from negative 2 to positive 22 points.',
               'Write two sentences for a service manager. Explain the estimate, uncertainty and a reasonable next evidence step.',
               'Report the estimate and range in points, flag that the data remain compatible with no effect and a meaningful gain, and name the follow-up or design needed.', """
Describe interval coverage.|What does 95 percent refer to in the repeated-sampling definition of a confidence interval?|Long-run coverage of the interval procedure under its assumptions|The proportion of people helped by the programme|The probability the model is factually correct|The fraction of this sample in the interval|Coverage describes the procedure under repeated sampling.
Read estimate and interval.|What is supported by an estimated 10-point gain with an interval from negative 2 to positive 22 points?|No gain and meaningful gains remain compatible with the analysis|A precise gain of exactly ten points is established|The study proves no gain is possible|Exactly 95 percent of participants improved|The interval expresses uncertainty around a point estimate.
Interpret a p value carefully.|What does a small p value alone fail to establish?|The practical importance of the estimated effect|That a specified testing method was used|That a test statistic can be computed|That a model supplied a reference distribution|The practical magnitude must be assessed directly.
Bound adjusted associations.|Why can a regression adjusted for measured age and travel distance remain biased?|Unmeasured conditions can still affect both offer and outcome|Adjustment guarantees random allocation|More covariates always eliminate selection bias|Regression automatically represents all nonrespondents|Model adjustment is limited by measurement and design assumptions.
Label exploratory findings.|A subgroup was chosen after examining results. How should its estimate be presented?|As exploratory with the selection clearly disclosed|As the original primary result|As independently confirmed evidence|As the only result worth reporting|Post hoc choice alters interpretation and needs transparency.
"""),
    ])
