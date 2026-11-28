"""Teaching and review items for mixed methods and ethical data collection."""


def build(course, module):
    return course(113, 'Mixed Methods and Ethical Data Collection',
                  'Mixed Methods and\nEthical Data\nCollection',
                  'Select an integrated design, pilot accessible collection tools and interpret convergent and divergent findings.',
                  [
        module('Design how the methods will connect',
               'Choose and justify a mixed-methods design with a defined integration point.', """
A mixed-methods design combines quantitative and qualitative evidence in response to a question that benefits from both. At the fictional Naro Access Network, a record review finds fewer completed referrals at one site. The counts show a pattern among recorded cases. Interviews may explain what happens during attempted contacts and whether the way the sites log completions differs. [R106]

In an explanatory sequential design, quantitative findings help select the qualitative enquiry. Choose interview invitations or prompts that illuminate a pattern, such as unexpectedly low completion at a location. In an exploratory sequential design, initial qualitative findings inform later measures, implementation or sampling. An interview about phone sharing might lead the team to develop and test a survey item about safe access. [R106]

A convergent design brings separately generated strands together for comparison within the same study period, when that timing fits the question. State what will be compared and which unit or period makes the comparison valid. If interview participants are not the same people as those in a register, integration may be at site level. Avoid attributing a person’s outcome to another person’s account.

Describe how the strands connect. Connecting can use one strand to inform which units enter another. Building can develop a collection tool from early findings. Merging can compare results in a joint display. Embedding can situate a qualitative enquiry within a wider trial or evaluation to study implementation. Plan how the integration advances a decision. [R106] [S103]

Write the purpose of each strand, timing, participants, contact choices, integration point and expected output. Simpler single-method designs are adequate for questions that only need one form of evidence. A new programme should check the time, privacy implications and staff skills of a proposed mixed design with its community advisers before beginning. [S104] [R106]
""",
               'Monthly records reveal a completion gap. The team can recruit people who encountered different booking outcomes.',
               'Select a sequential design and name what the first strand will guide in the second.',
               'Use an explanatory sequence if the counts lead to purposeful follow-up. Define the subgroup and interview questions that can help explain the gap.', """
Justify integration.|When is a mixed-methods design warranted for studying a referral gap?|When the size of the gap and the process behind it both matter to the decision|Whenever there is space for a larger budget|Whenever charts and quotations can fill more pages|Whenever interviews and records can stay in separate reports|The decision benefits from evidence on patterns and processes considered together.
Choose explanatory sequence.|Booking records identify an unexpected gap before interviews are sampled. What design does this resemble?|Explanatory sequential|Exploratory sequential|A one-time descriptive tally|An interview-only case report|The numeric pattern leads to qualitative enquiry.
Choose exploratory sequence.|Interviews develop concepts that become tested survey items. Which sequence is this?|Exploratory sequential|Explanatory sequential|A cross-sectional register census|An isolated quality dashboard|The qualitative strand informs development of the later quantitative tool.
Align the unit.|What should a team compare when register and interview samples cannot be linked at person level?|Results at a defensibly shared level such as site and period|Each interviewee with an arbitrary clinical record|Dates from different years as if simultaneous|Identities guessed from account details|A shared level avoids unsupported person-level conclusions.
Name the point of integration.|Preliminary response patterns are used to recruit interview participants. What is this integration move?|Connecting one strand to the sampling of the other|Calculating an average of both strands|Comparing two unlinked publications|Changing the outcome definition after publication|The first strand informs who is invited into the next one.
"""),
        module('Pilot accessible and ethical tools',
               'Pilot interview and survey tools for comprehension, access, consent and data quality.', """
Plan collection fields around a specific research purpose. Ask only questions the decision needs. Define who is eligible, which form applies and how voluntary participation will work. For each field identify why it is useful, who may see it and when it will be deleted or further protected. This protects privacy and makes the tool easier to complete. [S104] [S105]

Survey piloting tests wording, sequence, accessible formats and recording. A cognitive interview can ask participants to explain a question in their own words or describe how they selected an answer. Test whether the translated and original versions convey the intended meaning. Record when a category does not fit someone’s experience, when a question refers to an unclear period or when a skip pattern sends a user to the wrong item.

Offer alternative modes with attention to comparability. A self-completed survey can reduce interviewer influence for some questions. An assisted interview may be more accessible, and a private setting still matters. Record the mode and test whether different modes seem to produce systematic differences. Provide a safe decline option, and separate service access from decisions about taking part. [S104]

Check the participant information and consent process in the pilot. Explain research purpose, risks, voluntary choices, safe withdrawal arrangements, how findings will be shared and limits to confidentiality. Use accessible communication and check understanding without pressuring agreement. The data controller should confirm the applicable lawful basis and safeguards for collection and linkage. [S105] [S106]

Use synthetic data to test offline collection, validation, duplicate handling and exports before accepting participant data. Assign roles and document changes. If pilot feedback changes a scale or eligibility, date the revision and decide whether early responses are comparable. A collection log should record instrument version, supported modes, quality problems and how the team acted on them. [S103] [S108]
""",
               'An online item asks about accessible appointments, but respondents interpret the term as wheelchair access, price or travel time.',
               'Draft a pilot that separates these meanings and tests comprehension, privacy and an accessible alternative.',
               'Specify each dimension, use participant paraphrasing, offer an appropriate private alternative and document version changes and unresolved differences.', """
Collect purposefully.|What should a team do with an identifier that is unnecessary for the approved study purpose?|Omit it from the research tool|Collect it for possible future use|Publish it in the survey example|Copy it into all extracts by default|Minimising collection reduces burden and disclosure risk.
Test comprehension.|Which prompt best tests how a participant understood a draft survey question?|Can you say what the question is asking in your own words?|Would you say our question is excellent?|Can you select the answer I expect?|Can you skip this question without reading it?|A paraphrase gives evidence about interpretation.
Check mode effects.|What is useful when introducing assisted and self-completed versions of the same survey?|Track mode and check whether response patterns differ|Treat both modes as automatically equivalent|Exclude anyone who needs assistance|Ask staff to conceal the mode of completion|Mode and interviewer effects can affect comparability.
Support informed participation.|How can a team verify that participants understand a voluntary research invitation?|Ask them to describe their choices and what happens if they decline|Ask only for an immediate signature|Silence questions to preserve survey standardisation|Let the service worker decide for everyone|A respectful understanding check supports a genuine decision.
Version meaningful changes.|A pilot shows that an eligibility item was interpreted in two ways and the team revises it. What is needed?|Document the version change and assess whether earlier responses are comparable|Rewrite responses to fit the final wording|Delete the development history|Treat old and new fields as necessarily identical|A revision can change what is measured.
"""),
        module('Integrate findings without forcing agreement',
               'Create a joint display and write a finding that addresses divergence and data boundaries.', """
Integration links what the strands show. A joint display can place the same question, site or period in rows and the quantitative finding, qualitative finding, interpretation and action in columns. Prepare each strand’s result and limitation before merging. Name the integration level and the period. A good display lets readers see how an inference depends on both strands. [R106]

Agreement occurs when strands support a similar interpretation. Complementarity adds detail to a pattern. Divergence occurs when results create tension or point towards different explanations. A conflict may follow differences in participants, dates, definitions or the setting itself. Check these before choosing a narrative and preserve unresolved disagreement in the report. [R106]

Imagine 78 percent of referred people have an administrative appointment marked complete, yet several interviewees report that they received only an automated acknowledgement. The records may measure a system event and the interviews may describe the experience after it. Review a disclosure-safe sample of the workflow and clarify the variable. Treat this as a discrepancy to investigate. [S103] [R106]

Assess the quality of each strand on its own terms. An incomplete register with unclear coverage cannot become representative because interviews offer a plausible explanation. A small purposive sample supplies situated accounts rather than an estimate of prevalence. The IJSDS waterfront study helps surface local questions about barriers without supplying the distribution of outcomes for Naro. [R107]

Create a brief with a documented integrated claim, credible alternative explanation and next verification step. Involve people affected in interpreting potential consequences. Where quoting or linking poses disclosure risk, use protected access or appropriate summaries and explain what the restriction means. Leave the reader enough about the methods to assess the strength of the practical recommendation. [S104] [S105]
""",
               'Records show 78 percent complete. Interviewees describe automated acknowledgements and unresolved referrals.',
               'Draft one joint-display row with both findings, a candidate explanation, uncertainty and a verification action.',
               'Check how the system defines complete, verify the next service stage and keep the two findings visible while confirming the discrepancy.', """
Use a joint display.|Which row structure helps interpret an administrative rate beside relevant participant accounts?|Comparable unit, numeric finding, qualitative finding, inference and check|Staff name, password, private account and unrestricted download link|Reference count, page count, print date and invoice|Number, headline, award and author biography|A joint display makes the relationship between evidence strands inspectable.
Name divergence.|What does it mean when an administrative completion measure and participants’ reported service use disagree?|The strands diverge and the source of the discrepancy requires enquiry|Both findings automatically cancel out|The larger dataset must be correct|The experiences are necessarily unrelated to the service|A discrepancy is informative and should be examined.
Compare the definitions.|What is a sensible first check when counts say completed but clients say they only got a message?|Determine whether the two strands refer to different service stages|Average client accounts and percentages|Discard the accounts as soon as they conflict|Set a higher completion target without checking definitions|The sources may describe different events.
Keep inference boundaries.|Can a purposive interview sample make an incomplete register representative by agreeing with it?|No. Each strand retains its coverage and design limits|Yes. Agreement replaces a sampling frame|Yes. Interview depth always corrects undercoverage|No. Interviews cannot inform any service decision|Integration adds insight while preserving design limitations.
Set a verification action.|What step can resolve a joint-display discrepancy about completed referrals?|Audit the event definition and confirm the subsequent service stage|Remove the row from the display|Keep only the result preferred by the funder|Assume all administrative records measure outcomes|A targeted check tests the competing explanations.
"""),
    ])
