"""Legal aid referral documentation and access to justice."""
def build(course, module):
    return course(130, 'Legal Aid Referral Documentation and Access to Justice', 'Legal Aid Referral\nDocumentation and\nAccess to Justice',
                  'Triage an access issue, build a minimum referral record and verify a safe handoff.', [
        module('Triage urgency, objectives and access barriers', 'Conduct a first conversation that identifies urgent issues without offering legal advice.', """
A first conversation should make it possible for the person to describe their goal in privacy. Explain the worker’s role, what will be recorded and relevant confidentiality limits. Ask which channels are safe and accessible. A shared device can make a detailed callback or text unsafe even when the person has a phone. Distinguish agreement to speak from agreement to transfer information. [S129] [S130]

Check immediate safety, important dates and practical needs. An imminent hearing, release, eviction notice or service interruption can require prompt escalation to the appropriate professional or protection channel. Record the actual date reported and how it was obtained. Ask a qualified adviser about deadlines. A social worker should avoid calculating time limits or promising a remedy from a general reference. [S127]

Consider barriers likely to affect the next step. Discuss interpretation, disability access, travel, documentation, confidentiality and costs with the person. The national HiiL study describes varied justice journeys and is useful for framing such questions. Its observations do not establish which barrier applies in a particular case. [S131] [S128]

Create a referral directory with date checked, geography, mandate, contact channel, eligibility verification and alternative. Legal aid and a human rights complaint serve different purposes. A trained community paralegal or clinic may help people navigate information and services within applicable roles. Verify actual provider scope and capacity. [S126] [S127] [S130]

Use a triage note with the issue as reported, desired help, urgency, access needs, proposed route and responsible role. Include a safe fallback and an agreed check-in time. Keep only relevant information and avoid collecting case data in a public setting. Document decisions or exceptions under approved procedures. [S129]
""", 'A resident has a notice for next week and can only receive calls privately at certain times.',
               'Write a triage note covering time, confidentiality, assistance and follow-up.',
               'Record the date, safe contact window and prompt qualified referral. Agree on a fallback.', """
Ask for safe contact.|What should a worker check before sending a detailed follow-up text?|Whether the recipient can safely and privately receive it|Only whether the number has a country code|Whether the office has already printed the file|Whether every neighbour has a phone|Contact access and confidentiality differ.
Check time facts.|What belongs in the note about a hearing mentioned during intake?|The stated date and the source, with prompt verification if necessary|A predicted decision at the hearing|An unsupported replacement date|Only a statement that the case is urgent|A dated source helps the adviser assess urgency.
Match the route.|Which question helps decide between a legal aid referral and an agency complaint?|What assistance does the person need and which body can provide it?|Which office gives out more brochures?|Which route attracts more publicity?|Which route has the shortest printed name?|Options differ in purpose and mandate.
Check local access.|What should be done before relying on an older provider directory?|Verify current scope, capacity and access with authorised sources|Assume each entry is permanent|Send every case to the same address|Remove dates to keep it reusable|Provider arrangements can change.
Plan a safe next step.|What makes an urgent referral more reliable?|A named receiving route and a fallback if contact fails|A message with no recipient role|An agreement to wait indefinitely|A promise of case success|Continuity requires a reachable next step.
"""),
        module('Document facts and share only what is needed', 'Prepare a dated, attributed referral record with appropriate information controls.', """
A referral record helps the receiving service assess its role and arrange the next action. It should contain an identifier used under approved procedures, the goal, necessary dates, immediate needs and relevant information about access. Include how to contact the person safely. Obtain and record applicable authority and decisions before sharing details. [S129] [S130]

Separate three kinds of content. An observed fact might be that a worker saw a notice dated Tuesday. A reported account attributes what someone said. A professional assessment explains why a referral is proposed within the worker’s role. A receiving adviser can then judge which parts need confirmation. Avoid converting a report of discrimination into a legal finding.

Include an attachment only when it is needed and sharing is authorised. An entire case file can contain information about other people, unrelated health details and outdated allegations. Minimise fields, document the recipient and verify that the transfer channel is approved. Avoid sending case documents to a personal group chat or activity log. [S129]

Consider circumstances that affect confidentiality, such as safeguarding or other applicable duties. Explain foreseeable limits to the person early and seek prompt supervision when obligations conflict. Record the decision and use the designated process. Generalised classroom exercises do not require real cases or actual disclosures. [S129] [S130]

Work through a draft with another learner and check factual language, assumptions and dates. Ask whether the recipient can act and whether any field can be omitted. If a key item is unavailable, identify it as unknown and agree who can verify it. Protect later corrections and preserve an appropriate record of what changed. [S127] [S129]
""", 'A staff member wants to include complete unrelated case notes in a first referral sent to a broad team mailbox.',
               'Choose minimum fields, identify an unverified claim and propose a protected route.',
               'Include goal, dates, necessary facts and safe contact only. Attribute reports and verify the authorised recipient.', """
Separate observations and accounts.|Which sentence appropriately attributes a claim?|The resident reported being turned away on Monday|The agency was conclusively liable|The court will uphold the allegation|Everybody agrees with the report|Attribution distinguishes the account from an established finding.
Use minimum necessary details.|What should be left out of an initial legal referral unless relevant and authorised?|Unrelated family or health information|The service sought|The verified urgent date|A safe contact arrangement|Irrelevant details increase risk without helping the referral.
Verify the recipient.|What should staff confirm before sharing a protected attachment?|The authorised receiving role, need and safe transfer route|Only the size of the file|Only how many people are in the chat|Whether a public link is convenient|Protection depends on the recipient and route as well as the content.
Handle missing facts.|How should an unknown date be entered?|Identify it as unknown and assign verification|Choose an approximate date and label it confirmed|Use the report date as a replacement silently|Remove its significance from the case|Clear gaps help the recipient assess urgency accurately.
Record revisions.|What is appropriate when a key date in the referral is corrected?|Record the correction and notify the authorised recipient as needed|Delete all evidence of the earlier note|Publish both versions publicly|Change the date without any record|Traceability helps prevent conflicting or outdated decisions.
"""),
        module('Confirm the handoff and learn from barriers', 'Track referral stages and address unresolved access without disclosing case details.', """
Differentiate referrals sent, acknowledged, accepted and resulting in actual service. Acknowledgement signals receipt. Acceptance means the provider agreed to consider or handle the issue within its role. Only evidence of the relevant contact or support establishes service receipt. Define each stage so reports and practice use the same meaning. [S130]

With appropriate permission and procedures, confirm receipt and who owns the next step. Give the person an accessible explanation of what to expect and when to check again. Avoid promises that another organisation cannot meet. If the provider lacks capacity or access, use the agreed fallback. Keep choices and current consent in view. [S127] [S128]

Use a simple register with stage, due date, protected identifier and owner. Review overdue cases without exposing sensitive details to an unnecessary audience. A count of unresolved referrals can help improve a route, while sharing a rare case or small cell could identify a person. Confirm governance and publication safeguards. [S129]

Review which barriers persist. An example of 20 referrals sent, 16 acknowledged and 10 receiving advice would produce a 50 percent documented service rate among sent referrals, subject to the defined window and unknowns. Check whether missing follow-up or delayed measurement changes the interpretation. Include alternative explanations such as capacity and accessibility. [S131]

Discuss findings with providers and affected people through proportionate, safe methods. Ask who never reached the service and why. Assign actions and a review date, and confirm whether any change improved actual access. Community monitoring evidence cautions that feedback becomes useful when staff and decision makers can act on it. [R115] [S130]
""", 'Twenty referrals were sent, 16 acknowledged and ten received advice during the review window.',
               'Report all three stages and propose one follow-up and one system improvement to test.',
               'Use 10 of 20 for documented service and investigate the unresolved stages privately before changing the route.', """
Distinguish receipt and service.|Which event establishes the person received legal advice?|Documented confirmation of the advice contact under the agreed rule|The initial message was sent|A delivery icon turned green|The record was opened by an intake clerk|Sending and receiving meaningful help are distinct.
Calculate documented reach.|Ten of 20 sent referrals received advice in the defined period. What is the documented rate among sent referrals?|50 percent|80 percent|62.5 percent|10 percent|Use the requested denominator of sent referrals.
Use an accessible fallback.|What should happen if the primary provider is unable to offer needed interpretation?|Verify another appropriate accessible route with the person|Mark the referral as delivered regardless|Require a family member without checking preferences|Send protected information to everyone|Alternatives should preserve access, choice and privacy.
Protect monitoring data.|Which report format supports oversight without unnecessary identification?|Aggregated stages with a review for small-cell disclosure|Names paired with sensitive referral reasons|A public file of all case notes|A list of callbacks tied to home addresses|Aggregated and reviewed data support oversight and protect individuals.
Close the learning loop.|How can a supervisor tell whether a changed route helped?|Compare defined service receipt and access barriers after the change|Only count copies of the directory|Assume every acknowledgement indicates service|Check only the launch announcement|An outcome check follows the targeted barrier.
"""),
    ])
