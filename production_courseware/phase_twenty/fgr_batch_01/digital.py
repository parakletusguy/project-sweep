"""Digital fundraising and responsible storytelling."""
def build(course, module):
    return course(127, 'Digital Fundraising and Responsible Storytelling',
                  'Digital Fundraising\nand Responsible\nStorytelling',
                  'Design an accessible campaign, assess story safeguards and interpret verified funnel measures.', [
        module('Design a transparent digital appeal',
               'Write an accessible appeal and verify payment, consent and trust requirements.', """
A digital appeal should clearly identify the organisation, intended use of funds and basis of any impact claim. State whether gifts are one-off, recurring or restricted, with terms that people can understand. Provide an accessible route for questions and support. Use a verified organisation-controlled payment destination and confirm the donor can review the amount before authorising it. [S116] [S117]

Match the channel to the audience and purpose. A short page with meaningful headings, readable contrast and tested keyboard use may serve people better than multiple complex forms. Offer low-bandwidth options and an appropriate alternative where feasible. Test the journey from message to confirmation on a small screen and include assistive or supported use.

Avoid manipulative defaults, artificial urgency and ambiguous cancellation. Make recurring giving an informed choice and explain how an authorised donor can change it. Separate optional updates or recognition from the transaction. Verify relevant processing and preferences before using analytics or communication tools or sharing data. Keep enough audit evidence to reconcile payments and investigate support requests. [S117] [S118]

Plan owners for message approval, payment reconciliation, safeguarding, support and corrections. Run a synthetic test transaction through the approved testing route to check amount, receipt, reporting and failure handling. Make clear where the campaign ends and where ongoing donor stewardship begins. Agree when to stop the campaign if the destination, charge or message cannot be verified. [S123]

Review the appeal as a community member and as a service user. Check plain language, dignity, eligibility implications and foreseeable risks. Explain how the campaign will monitor revenue and possible harm. Record the approved version, where it may appear and who can correct it. [S116] [S121]
""",
               'A page uses small white text, defaults to a monthly gift and gives no visible details about permitted use.',
               'Specify three prelaunch fixes and a way to test the payment and receipt flow.',
               'Make the content readable, ask people to select recurrence explicitly and state the use and terms. Test confirmation and reconciliation with an approved synthetic route.', """
Explain fund use.|What should a donor be able to determine before paying?|Who receives the gift and how it is intended to be used|Only the colour of the campaign banner|Only the name of the web designer|Which client will receive personal favour in return|Transparent purpose and recipient support informed giving.
Make recurring choice clear.|Which design supports meaningful choice about a recurring gift?|An explicit selection and clearly described frequency and change route|A hidden recurring default|A cancel route visible only after a charge|A preselected option without explanation|People need understandable choices and terms.
Test accessibility.|Which check helps validate the appeal for more users?|Complete the path with keyboard and small-screen constraints|Review only a desktop screenshot|Assume a graphical banner represents all text|Remove all labels to make space|Testing the actual journey can reveal obstacles.
Separate data purposes.|Which choice requires a distinct assessment from sending a receipt?|Adding the donor to future campaign communications|Showing an authorised receipt confirmation|Recording the amount on the transaction record|Resolving a payment support query|Optional communications have their own purpose and choices.
Protect the payment route.|What should staff do if the campaign payment destination cannot be validated?|Pause the appeal and resolve the issue with the authorised owner|Ask donors to pay through an unverified personal address|Tell donors to ignore the unexpected destination|Publish more ads without review|People need a trustworthy payment route before the appeal proceeds.
"""),
        module('Review stories for dignity and risk',
               'Assess contributor choice, indirect identification and whether a story can safely be shared.', """
A campaign story is a representation of people, circumstances and choices. Start with purpose and ask whether the message can rely on aggregate findings, a clearly labelled fictional example or another safer approach. Avoid stereotypes, distress as spectacle and claims that one person’s experience represents all service users. Invite perspective without pressuring participation. [S116] [S121]

Explain who will receive a proposed story, the platforms, reuse, duration and foreseeable limits to withdrawal. Allow free refusal without affecting access to services. For children, assess best interests, the child’s views, applicable caregiver permission and safe practice. Approval does not resolve risks of harm or stigmatisation. Protect the person before publishing. [S121]

Check indirect identification through school crests, background, distinctive workplaces, location, uncommon details or combination with prior posts. A blurred face or changed name may leave enough clues to identify a child or household. If disclosure risk remains, use an aggregate or fictional explanation under approved procedures, or withhold the example. [S121] [S118]

Show agency and context. Describe what people and community partners are already doing and which structural conditions shape access. Label re-enactments, illustrations and composites accurately. Do not invent a testimonial, imitate a real participant or imply that a generated image documents an actual event. Have a qualified reviewer check factual claims, rights and portrayal. [S116] [S122]

Set a documented approval and review flow for story versions, platforms and permissions. Agree who can respond to new risks and requests to withdraw use. Plan corrections and takedown where feasible and explain that third-party copies may persist. Keep sensitive participation and review records restricted. Assess both audience reaction and effect on the people portrayed. [S118] [S121]
""",
               'An appeal proposes a photo of a child with the face blurred. The uniform and school sign remain visible.',
               'Identify residual risk, select a safer communication approach and specify an approval step.',
               'The uniform and setting may identify the child. Use an aggregate result or clearly labelled illustration, with safeguarding and factual review before release.', """
Choose a safer representation.|What can convey a service need when an individual disclosure would create harm?|An accurate aggregate description or clearly labelled fictional example|A more dramatic version of the same exposed story|A real identifying photograph without review|A fabricated quote attributed to a client|Alternative formats can communicate needs without exposing a person.
Protect free choice.|What must be made clear before asking someone receiving services to share a story?|Their decision will not affect service access|They need to take part to preserve eligibility|A worker can decide for them regardless of context|Public coverage of the story is unimportant|Participants need a genuine choice.
Check indirect identification.|Which detail may still reveal a child after a face is blurred?|A visible school badge and distinctive location|A fully generic illustration with no identifying features|An accessible group-level chart|The general description of the service type alone|Context clues can identify people.
Label generated or composite content.|How should a fictional re-enactment used in an appeal be introduced?|As an illustration with accurate limits on what it depicts|As a confirmed photograph of an actual named client|As evidence that everyone had the same experience|As an actual quote even if it was composed|Clear labelling avoids misleading readers.
Plan a response to new risk.|What should a communications lead prepare before publication?|An approval record, review owner and feasible correction or takedown route|A guarantee every internet copy can be removed|An automatic right to reuse indefinitely|A plan to ignore later concerns|The team needs a practicable response to changed circumstances.
"""),
        module('Measure conversion and assess trade-offs',
               'Define conversion and net income measures and examine campaign evidence and adverse signals.', """
Map the funnel from eligible exposure through page visit, donation attempt and cleared gift. Define the unit and period for each stage. Visits, unique people and transactions are different. Establish duplicate rules, refund handling and how interrupted or incomplete attempts will appear. Privacy and access safeguards apply to measurement as well as campaign messaging. [R112] [S118]

Suppose 240 eligible unique visitors enter a campaign page and 24 make a cleared gift. Conversion is 24 out of 240, or 10 percent. If 36 begin payment, the payment-start-to-cleared rate is 24 out of 36, or about 66.7 percent. Read the measures together to identify where to investigate, taking into account data quality and availability.

Measure net contribution as well as participation. Subtract defined costs and refunds from observed receipts under consistent rules and reconcile with verified payment records. A rise in gifts may be accompanied by increased fees, stress, opt-outs or accessibility barriers. Review those signals alongside money and protect the confidentiality of people who report concerns. [S116] [S123]

Before comparing two appeals, specify the population, time, outcome and expected change. If audiences, timing or exposure differ, those factors may explain an observed difference. Controlled testing can help when ethical and feasible, provided both options respect dignity and voluntary choice. Recent giving research highlights why stated intention and recorded behaviour need separate measures. [R112]

Document what the results support, what remains unknown and which adjustments are authorised. Invite relevant worker and participant feedback when interpreting harms or inaccurate claims. Set a review date, a clear stop condition and a proportionate evidence check. Preserve approved reports without retaining unnecessary tracking or personal data. [S118] [S119]
""",
               'There are 240 eligible unique visitors, 36 payment starts and 24 cleared gifts. An accessibility complaint accompanies a traffic increase.',
               'Calculate visitor conversion and payment completion, then choose a check before scaling.',
               'Visitor conversion is 10 percent and payment completion is about 66.7 percent. Reproduce the accessibility barrier and verify the payment records before scaling.', """
Define the funnel stages.|What follows a payment start in the campaign’s recorded funnel?|A cleared gift when funds settle under the agreed rule|A gift that can be counted without settlement evidence|A unique visit for each page refresh|An opt-in for all future appeals|A recognised gift needs the defined actual transaction outcome.
Calculate visitor conversion.|What is visitor conversion for 24 cleared donors from 240 eligible unique visitors?|10 percent|6.7 percent|24 percent|66.7 percent|Divide cleared donors by eligible unique visitors.
Calculate payment completion.|Twenty-four of 36 payment starts result in a cleared gift. What is the completion rate?|About 66.7 percent|10 percent|15 percent|36 percent|Use payment starts as this denominator.
Interpret an audience change.|Why might comparing an appeal sent to existing donors with one sent to first-time visitors mislead?|Prior relationships can affect response independently of the campaign|Every exposure count is necessarily unique|Transaction records cannot be verified|The two groups must always behave identically|Differences in audience can explain different response.
Review safeguards before scaling.|What should happen if page traffic rises but an accessibility complaint is verified?|Correct the barrier and recheck the journey before scaling|Treat more traffic as proof there is no barrier|Remove support contact details|Ask complainants to use only the failing path|Access failures remain important even with higher activity.
"""),
    ])
