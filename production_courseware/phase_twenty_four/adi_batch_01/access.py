"""Accessible services, assistive technology and inclusion."""


def build(course, module):
    return course(145, 'Accessible Services Assistive Technology and Inclusion',
                  'Accessible Services\nAssistive Technology\nand Inclusion',
                  'Audit an access journey and plan an assistive technology referral that follows the person’s goals, use and support needs.', [
        module('Audit an inclusive service journey', 'Document service barriers and test corrective actions across the whole user journey.', """
Start with a real task a person needs to complete. For a community clinic, trace finding the appointment information, booking, reaching the site, checking in, communicating privately and receiving follow-up instructions. Invite people with different access needs to review the journey safely. Add the steps the service controls and the ones requiring a partner. [S155] [S157]

At the site, log the feature, location, conditions and consequence. A heavy entrance door may block someone who could otherwise reach the waiting area. A public check-in desk can create difficulty for an interpreter user needing a private conversation. Ask users about the effect and request competent assessment where construction or formal compliance is involved. [S156]

Distinguish observed function from measurements. A checklist can prompt the team to examine entrances, signage, seating, sanitation and emergency communication. Formal dimensions and compliance conclusions require the applicable standard and a competent assessment. Prioritise barriers that prevent any access or create immediate risk and assign both a temporary measure and a durable correction. [S156] [S157]

In Ajala Ward, a clinic places a portable sign outside the accessible doorway, while the receptionist directs everyone to the main steps. Test whether the sign, route instruction and staff briefing work together. Include a person who cannot read the sign and confirm that the proposed fix still allows private and independent intake.

Define an end-to-end measure. For example, count participants who can book and arrive using a chosen route within the observed testing period, and record unresolved steps separately. Record the date, test conditions and owner. Review with users before classifying the service improvement as ready for wider use. [S155] [S157]
""", 'An accessible doorway exists, but appointment instructions send users to the main staircase.',
             'Map arrival and intake, propose a same-day workaround and state how to verify a lasting correction.',
             'Address the service instructions and staff practice as well as the route. Test from booking to private intake.', """
Audit the complete task.|What shows whether a selected route actually provides access?|A user can book, arrive, enter and complete private intake along that route|A ramp appears in a photo|A leaflet lists a different facility|A staff member heard complaints last year|A whole-journey check reaches the service outcome.
Record the practical access effect.|How should the audit describe the doorway problem?|The appointment instructions direct users to steps and do not identify the accessible entrance|The site feels like it could be modernised sometime|Nobody needs access help because the door exists|All users have the same expected route|Evidence points to the action the service needs to take.
Use competent technical review.|What should staff do when a construction dimension needs formal assessment?|Check the applicable regulation and ask the qualified facilities or inspection role|Estimate it from an image and issue a compliance claim|Use a courtesy survey as the official measurement|Assume the nearest example applies to every site|Formal compliance decisions require competent assessment.
Prioritise service-blocking barriers.|Which issue calls for the fastest interim correction?|Users cannot reach the only available intake desk safely|A decorative notice has an old colour|The staff badge looks crowded|A floor plan has an unrelated spelling concern|The issue blocks the ability to enter and receive services.
Verify corrective actions together.|How can staff test whether signage and instructions work together?|Walk the actual booked route with users and check where they are directed|Print a sign without telling booking staff|Ask only the facilities manager about the sign purchase|Close the action when the label is installed|A task-based test checks the interaction between changes.
"""),
        module('Check digital communication and booking access', 'Apply selected WCAG checks and offer an equivalent way to complete the service.', """
Digital accessibility is part of a service journey. Begin with one critical task, such as making an appointment from a mobile page. Identify what must be perceived, operated and understood. A readable invitation alone cannot make a form usable if users cannot identify its controls or recover after an error. [S158]

Test keyboard access for every interactive step, looking for visible focus and controls that can be reached and operated in order. Check whether fields have meaningful labels, whether instructions describe required entries in text and whether errors can be located and corrected. Use approved test accounts or synthetic inputs in training. [S158] [S163]

Review alternatives for information. Meaningful images need an appropriate text alternative, and instructional audio or video may need captions or an accessible equivalent under the applicable standard. Check contrast and readability in representative conditions. Arrange user testing with appropriate access support, interpreting automation reports as one source of evidence. [S158]

An alternate booking route should support equivalent choices and privacy. If the web form is inaccessible, offer a usable telephone or assisted route without charging extra or imposing an unnecessary delay. Ask the person what works instead of assuming that a phone channel serves every caller. Keep work on the primary digital route moving. [S155] [S157]

In fictional Ajala Ward, an error appears as a red border with no useful text. The team records the field and browser conditions, assigns accessible error feedback and provides a temporary booking path. Test again with keyboard and assistive technology users. Report the checks actually performed without claiming full conformance from limited tests. [S158]
""", 'A booking form flags missing fields only by colour and its keyboard focus is hard to see.',
             'Write two acceptance checks, an accessible interim route and a note explaining the limits of the review.',
             'Require visible focus and named error feedback. Check completion with representative users and report the scope.', """
Define a critical digital task.|Which test checks an important barrier in context?|Complete booking, receive a confirmation and recover from an intentional field error|Count how many pictures appear on the home page|Inspect the colour of the logo only|Check font names without using the form|A complete task exposes problems that a visual inspection can miss.
Check visible keyboard focus.|What should somebody navigating a booking form by keyboard be able to tell?|Which control will receive the next action|How many visitors have booked previously|Who built the scheduling tool|Which browser the receptionist uses|A visible focus indicator helps people follow their position.
Make errors perceivable.|What helps a caller using the web form find and correct a missing date?|A clear text error tied to the date field and instructions for correction|Only a red outline|An unlabelled icon next to the form header|An error message that vanishes before it can be read|Named and linked feedback supports recovery.
Preserve equivalent options.|What makes an alternate appointment channel appropriate?|It offers the same usable booking options, timing and confidentiality|It adds an unexplained service charge|It accepts requests only during a narrower period without reason|It requires the caller to disclose a diagnosis publicly|Equivalent access preserves practical service choice.
Report a bounded finding.|How should a selected accessibility check be described?|Name the task, conditions and criteria checked and state what requires further review|Declare full conformance for every part of the site|Mark every other page as inaccessible by default|Report only the automated scanner score|A scoped statement reflects what evidence was collected.
"""),
        module('Coordinate assistive technology access and follow-up', 'Plan a qualified referral that covers person goals, fitting, training, maintenance and review.', """
Assistive technology includes products and related systems and services that support functioning and participation. Begin with the activity a person wants to do and the physical, social and communication context. Devices can prove unusable if they are selected without considering the environment, support preferences or the ongoing cost of supplies and repair. [S159]

Use a qualified assessment and fitting route for the relevant product and situation. The service coordinator can explain service options, arrange a referral and give the provider the agreed minimum information. Selection, fitting and adjustment require competent staff within scope. Ask what the person has tried before and whether there were problems they want addressed. [S159] [S160]

Build training and follow-up into the pathway. Ask whether instructions are accessible, who can make repairs, how the person can report discomfort or difficulty, and what happens during a service interruption. A product delivered into storage is an output. Actual use in the intended setting and progress toward the person’s goal are separate observations. [S159]

In Ajala Ward, a participant wants to hear their weekly cooperative meeting and the room has poor acoustics. A relative wants the service to buy a device immediately. The coordinator discusses interim communication preferences, arranges suitable qualified assessment and asks the meeting organiser to review the room and information format. [S157] [S159]

At follow-up, ask whether the chosen product or support helps the agreed task and how consistently it can be used. Record difficulties, the action owner and safe alternative arrangements while any issue is resolved. A person may decide to change support or discontinue it. Check their preferences and refer concerns requiring qualified follow-up. [S159] [S163]
""", 'A cooperative member wants to participate in discussion, and a relative asks staff to buy a device before an assessment.',
             'Draft a goal-led referral and a follow-up that also addresses the room and communication arrangements.',
             'Make qualified assessment, training, maintenance and a usable interim option visible in the plan.', """
Start from the desired activity.|Which question belongs first in the referral conversation?|What part of the weekly meeting would you like to take part in and what support works for you?|Which device matches the family’s first suggestion?|How quickly can staff dispose of the current equipment?|Will the group pay for the most expensive product?|The intended task and setting guide a qualified referral.
Use a qualified fitting pathway.|What should a coordinator do when a new product may require fitting?|Refer to an appropriate qualified provider with permission and relevant information|Select and adjust the device without training|Copy a product chosen for a different person|Ask a family member to certify technical fit|The provider assesses and fits the appropriate product within scope.
Include aftercare before delivery.|Which information supports ongoing use of an assistive product?|Training arrangements, repair route and what to do if use becomes difficult|Only a signed delivery receipt|A supplier poster with no contact route|A statement that no further help is available|Aftercare is part of useful and sustainable access.
Record use independently of receipt.|Which measure shows progress toward the person’s meeting goal?|The person reports using the agreed support to follow and contribute to discussions|A product was invoiced|The referral form was sent|The device was delivered unopened|Actual use and participation demonstrate different evidence from delivery.
Consider the environment as well.|What else should the cooperative consider while a device referral is in progress?|Change meeting communication and the room arrangement in consultation with the person|Cancel all discussion|Assume a device will fix every barrier|Require the person to attend without any support|Environmental arrangements can improve access before and after fitting.
"""),
    ])
