"""Teaching and review items for research ethics, stewardship and reporting."""


def build(course, module):
    return course(115, 'Research Ethics, Data Stewardship and Reporting',
                  'Research Ethics,\nData Stewardship\nand Reporting',
                  'Plan ethics and data governance, assess disclosure risks and produce an accountable research brief.',
                  [
        module('Plan ethics before recruiting',
               'Identify consent, role conflict, oversight and participant-safety decisions before collection.', """
Research oversight begins during design. Define who is being asked to participate, what is collected, how it is used, who makes decisions and what burden or risk may arise. For real work, seek an applicable institutional determination and document it before recruitment. Calling an activity evaluation does not settle the ethics and governance requirements. [S103] [S104]

Respect self-determination through an understandable and voluntary process. Explain the purpose, tasks, risks, expected benefits, confidentiality limits, recording choices, what happens when someone declines and feasible withdrawal arrangements. Provide time and a safe channel for questions. Make participation separate from service eligibility, particularly when caseworkers hold power over access. [S104]

Ethical agreement to participate and the lawful basis for processing personal data address different issues. A signature does not by itself resolve reuse, linkage or disclosure. In Nigerian settings the controller should identify the applicable basis under the Act and relevant implementation directive and document requirements for sensitive or higher-risk processing. Formal guidance depends on the actual project. [S105] [S106]

Anticipate distress, unsafe communication and mandatory or organisational reporting limits. Define which staff are competent to respond, what escalation is available and how to offer support without inappropriate promises. Include safeguards and accessible options for people whose usual channels are shared or controlled by others. Explain limits to privacy before asking about potentially sensitive experiences. [S104]

Identify role conflicts and differing interests. At the fictional Naro Access Network, a funder wants a named testimonial while clients depend on the service for advice. Provide an independent invitation, minimise disclosure and document the funder's involvement. Seek renewed approval for material scope changes before they occur. Keep separate records of the ethical determination and stewardship responsibilities. [S104] [S106]
""",
               'A funder asks a caseworker to collect named stories and signatures from current clients at mandatory appointments.',
               'Identify three design changes, one disclosure risk and the two authorisations or determinations to check.',
               'Separate recruitment from service access, obtain voluntary participation, avoid unnecessary identifiers and confirm applicable ethics oversight and lawful processing with authorised staff.', """
Seek a governance determination.|What should a team do before enrolling service users into an evaluative study with sensitive data?|Obtain the applicable ethics and governance determination|Assume any activity called evaluation is exempt|Ask participants to retroactively approve the entire study|Publish participant records before deciding|The nature and context of the project determine oversight needs.
Protect voluntariness.|Which choice best reduces pressure on clients who depend on the recruiter for services?|Use an independent participation route with clear service impartiality|Move the survey inside a mandatory benefit decision|Tell clients their place depends on agreeing|Require staff to observe every refusal|Separate decisions protect participants’ choice.
Separate consent and processing basis.|What remains necessary after an interview participant gives voluntary ethical agreement?|Confirm applicable lawful processing and safeguards for the planned use|Treat all future reuse as authorised automatically|Waive every disclosure review|Transfer participant identifiers to anyone requesting them|Ethical agreement does not settle all processing duties.
Explain confidentiality limits.|When should foreseeable limits to confidentiality be explained?|Before a person decides what to disclose|Only after a confidential disclosure is made|After the report enters the public archive|Only to the person entering the data|Informed choice requires advance understanding of relevant limits.
Handle scope changes.|A funder requests a new public use that was outside the approved plan. What comes first?|Pause the new use and obtain the relevant review or authorisation|Publish first because the project already exists|Alter consent records to imply agreement|Transfer source records without review|A material change needs a fresh determination under the relevant rules.
"""),
        module('Steward data across the lifecycle',
               'Describe a data flow and specify safeguards, access, retention and disclosure review.', """
Draw a research data flow showing collection, secure transfer, storage, analysis, reporting, sharing and disposal. At each point identify the responsible role, the fields needed, who may access them and the authorised destination. Use synthetic records for classroom practice. Real projects must follow the approved controls and confirm applicable obligations before processing any personal data. [S105] [S106]

Minimise collection and separate identifiers when possible. A coded dataset may replace names with study identifiers while a separate linkage key permits re-identification. It remains sensitive and may still be personal data. A claim that data are anonymous needs a defensible assessment of identification risk, including information another person could reasonably combine with the dataset. [S105]

Apply access by role and purpose. Recruitment staff may need contact details while most analysts need a limited coded extract. Keep the key protected and restrict access. Record approvals, version information and transfers. Plan how access will be withdrawn when roles change. Confirm retention periods and disposal methods against the purpose and applicable obligations. [S105] [S106]

Evaluate disclosure in tables, quotations and combined releases. A cell of one can identify a participant in a small service catchment. A suppressed cell may be recovered from totals and other visible cells unless related disclosures are considered. Protection choices can include grouping, complementary suppression, limited access or withholding. Choose controls based on actual disclosure risks and the decision’s evidence needs. [S105] [S106]

Write an incident and correction procedure. Define how staff report a suspected disclosure internally, who assesses the event and who determines applicable notifications. Maintain a dated record without spreading the sensitive material. Keep disclosure-safe metadata, analysis code or synthetic examples for reproducibility where real records cannot be shared. Review stewardship throughout the project. [S106] [S108]
""",
               'A public table hides the only small cell, but the remaining counts and total reveal its value.',
               'Explain the disclosure route, choose a safer release and name who should review a data-handling incident.',
               'Recoverability from totals defeats single-cell suppression. Review complementary suppression, coarser groups or controlled access. Follow the approved escalation route.', """
Map data flows.|What should be recorded for each transfer of a research extract?|The responsible role, purpose, authorised destination and permitted content|Only the file extension|The preferred report colour|A generic project title with no receiver|A data flow documents who transfers what, why and where.
Distinguish coded and anonymous data.|An analyst obtains coded data while a protected key can relink names. What is the sound conclusion?|The data are pseudonymised and still require protection|The data are necessarily anonymous|The dataset is safe to release without review|Coding automatically erases all indirect identifiers|Relinking and indirect clues mean identifiers can be recovered.
Limit access by role.|Who should ordinarily receive the identity linkage key?|Authorised roles with a documented need for relinking|All readers of the public report|All analysts regardless of their task|Anyone who can view an aggregate chart|Least privilege limits the key to those needing it.
Check complementary disclosure.|How could a reader recover a hidden cell value in a published count table?|Subtract the other visible cells from the displayed total|Read the legend’s theme colour|Count the references at the end|Convert the title into an index|Other reported data can reveal a value suppressed in isolation.
Respond to incidents.|What should staff do after noticing a potentially identifying extract was disclosed?|Use the designated reporting route and preserve a restricted incident record|Forward the extract to everyone for advice|Delete all records without documenting the event|Wait for a public complaint before escalating|The authorised route supports a proportionate assessment and response.
"""),
        module('Report findings and limitations transparently',
               'Prepare a reproducible, accessible brief with deviations, limits and a correction route.', """
Start with the question, decision audience, approved purpose and evidentiary strength. A reader should see what was observed, how the people and data were selected, which analyses were planned and how the conclusions were reached. Name whose experience is missing and any conflict of interest. State the finding in terms the design supports. [S103] [R103]

Date an analysis plan before examining relevant results where feasible. Include the population, outcome, main comparison, handling of missingness and intended sensitivity checks. Log amendments and explain why they occurred. Exploratory analysis can generate useful hypotheses when it is labelled and not presented as prespecified confirmation. A public registration should contain disclosure-safe information and follow the study approval. [S108]

Issue a compact evidence statement with the magnitude, denominators, period, uncertainty and practical significance. Add a plain-language text description to charts. Maintain terms and denominators across reports or clearly mark a change. Explain the limits on causal claims and transfer. For qualitative or mixed reporting include role and context, the relationship between data and themes, and disagreements across strands. [R104] [R105] [R106]

Prepare review copies for both technical and community audiences. An appropriate community feedback process can reveal harmful framing, misinterpretation or excluded perspectives. A reviewer should be able to reproduce key calculations using approved inputs or synthetic demonstrations. Keep a version log so a reader can see later amendments without obtaining confidential material. [S104] [S108]

Agree a correction procedure and named owner before release. If a published denominator is wrong, record the corrected figure, what changed and the consequences for conclusions. Notify relevant groups through the agreed accessible route. Store and share code, dictionaries and annotations only as authorised. Transparency includes explaining the reason for limits on disclosure. [S103] [S105]
""",
               'An outcome brief drops incomplete records, reports a post hoc subgroup as planned and promises a public download of client-level rows.',
               'Rewrite the reporting plan to address selection, exploratory results, safe reproducibility and corrections.',
               'Add the missingness count and scope, label the subgroup exploratory, publish disclosure-safe methods or synthetic examples and assign a documented correction owner.', """
Make the question inspectable.|Which report detail helps readers judge what a completion result means?|The eligible population, observation window and completion definition|The designer of the cover graphic|The number of slide transitions|The file’s storage capacity|A result depends on who and what were measured and when.
Preserve analysis provenance.|A team adds a new outcome after seeing results. How should it record that outcome?|As exploratory with timing and rationale documented|As the sole prespecified outcome|As an independent replication|As evidence whose selection requires no discussion|Clear provenance helps readers judge the strength of the finding.
Communicate accessibly.|What should accompany a chart that shows two rates with small counts?|Clear labels, denominators and a plain-language summary|Only colour distinctions between groups|An inaccessible image without text|A headline that omits the sample|Readable labelling and counts support interpretation.
Share safely for reproducibility.|If client-level data cannot be disclosed, what may still help someone assess the analysis?|Approved code, a data dictionary and synthetic or aggregate examples|The unredacted client register|The protected identity key|A promise with no methods|Disclosure-safe materials can demonstrate analytic steps.
Correct a material error.|After finding a published denominator is wrong, what should the report owner do?|Publish a dated correction and explain its effect on the conclusion|Silently change the number and deny any revision|Delete the denominator from every version|Retain the error to preserve the original story|A transparent correction supports accountable use.
"""),
    ])
