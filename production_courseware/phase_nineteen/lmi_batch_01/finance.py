"""Financial management and internal control lessons."""
def build(course, module):
    return course(118, 'Financial Management and Internal Controls', 'Financial\nManagement and\nInternal Controls',
                  'Build a cost and cash plan, investigate variances and design proportionate internal controls.', [
        module('Build a budget and cash forecast',
               'Turn a service plan into activity costs, funding restrictions and a time-based cash forecast.', """
A budget estimates resources needed to deliver a plan. Start with service volumes, unit costs and timing. Aro Bridge forecasts twelve outreach days at NGN 25,000 per day for travel and supplies. This is NGN 300,000 before supervision, premises, administration or accessibility costs. Record assumptions and separate fixed commitments from costs likely to vary with volume. [S113]

Direct expenditure can be assigned to an activity. Shared costs serve several programmes and should be allocated using an approved, defensible method that reflects use where appropriate. Include the cost of safeguarding, translation and reporting. Check whether the funding agreement allows shared costs, and avoid charging the same cost twice. Include assumptions about inflation and delayed receipts. [S110]

Distinguish committed funds from cash in the bank. A financially viable project can still have a short-term cash shortfall when payments are due before receipts. Forecast opening cash, dated inflows, dated outflows and closing cash by period. For example, NGN 100,000 opening cash plus NGN 200,000 receipts minus NGN 260,000 payments gives NGN 40,000 closing cash.

Identify commitments and restricted funds. A grant earmarked for transport cannot be treated as available for unrelated payroll unless the terms and authorised approvals allow that use. A forecast should show which balances can cover specific costs and what assumptions could change them. Confirm grant, accounting and local obligations with the responsible finance role before commitments are made. [S110] [S111]

Write a response plan for pressure. Clarify which spending is necessary to protect existing clients, which activity can move and who may approve any variance or budget change. Update the cash forecast after receipts or costs change. Give the board or delegated committee a concise view of timing, risk and corrective action. [S110] [S113]
""",
               'Opening cash is NGN 100,000, an unrestricted receipt is NGN 200,000 and scheduled payments total NGN 260,000. A separate grant is restricted to transport.',
               'Calculate closing unrestricted cash and identify an option if the unrestricted receipt arrives late.',
               'Closing unrestricted cash is NGN 40,000 on time and negative NGN 160,000 without the receipt. Seek an authorised cash and service-continuity response.', """
Use cost drivers.|What is the direct cost of twelve outreach days at NGN 25,000 each?|NGN 300,000|NGN 25,000|NGN 250,000|NGN 350,000|Multiply the planned activity by its unit cost.
Allocate shared cost responsibly.|What is appropriate when allocating a shared supervision cost across projects?|Use an approved basis and check that funding terms permit the charges|Charge the full cost to every project|Allocate only to the donor unlikely to check|Use an unexplained equal share despite substantial differences in use|A documented allocation supports accurate and allowable reporting.
Forecast cash timing.|What is closing cash if opening cash is NGN 100,000, receipts are NGN 200,000 and payments are NGN 260,000?|NGN 40,000|NGN 160,000|NGN 200,000|NGN 560,000|Add opening cash and receipts and subtract the payments.
Respect funding restrictions.|Which payment can a transport-only grant normally cover, subject to approved terms?|An eligible trip within the grant scope|Any general payroll shortfall|Any invoice that arrives first|A board expense unrelated to transport|Availability depends on the approved purpose and conditions.
Respond to cash pressure.|What is the next step if a receipt delay creates a projected cash shortfall?|Escalate early with dated obligations, feasible options and authority needed|Assume receipt dates never shift|Postpone informing anyone until bills are overdue|Pay unrelated expenses from restricted balances automatically|An early forecast allows an authorised response.
"""),
        module('Design and test internal controls',
               'Distinguish preventative and detective controls and apply independent checks to procurement.', """
An internal control helps an organisation meet operations, reporting and compliance objectives. Start with a risk and design a control to address it. An approval before committing money can help prevent unauthorised spending. A reconciliation after payment can detect mismatches. A useful control specifies who performs it, when, what evidence remains and what happens if it fails. [S110]

Map an expenditure from request and authorisation through receipt, payment and reconciliation. Separate incompatible duties where practical. A requester can explain the need, an authorised second role can approve it and a receiving role can confirm delivery. Someone independent of making payments should review reconciliations. Check the job and limits, since titles alone do not prove independence.

In a small organisation, perfect separation can be difficult. A proportionate compensating approach might use independent statement review by an authorised trustee, limited bank approvals and a dated record of exceptions. Verify whether that review actually occurs and whether the reviewer has sufficient access to match transactions with supporting evidence. Document unresolved risks. [S110] [S111]

Apply procurement controls in proportion to risk and applicable thresholds. Record specifications, quotations where required, conflicts, approved exceptions and delivery. Look for changes to vendor details through an independently verified channel under approved procedures. Compare the order, delivery record and invoice before paying where appropriate. Keep records protected and accessible to authorised reviewers. [S110]

Test controls during routine work. Inspect a sample and look for evidence of authorisation, receipt and reconciliation. Record who approved missing evidence or stopped payment. If an exception occurs, protect the record, route it to the designated person and adjust the control. Avoid treating a missing signature alone as proof of wrongdoing. [S110] [S115]
""",
               'The same worker requests a purchase, approves it, pays the invoice and reconciles the account.',
               'Identify the incompatible duties and propose a feasible independent approval and review.',
               'Separate approval and reconciliation from payment where possible. Set an authorised trustee’s review of statements and receipts if staff capacity is limited.', """
Start with the risk.|Which control responds to unauthorised commitments before an order is placed?|Required approval by a delegated person before committing funds|A chart showing the logo of the supplier|A discussion after records are discarded|An annual total without supporting documents|Advance approval is a preventative control.
Recognise a detective control.|Which check can detect a payment omitted from the ledger?|Compare the bank statement and ledger through reconciliation|Increase the number of payment request forms|Apply a new heading to the budget|Rename the payment folder|Reconciliation identifies discrepancies between records.
Separate incompatible duties.|Who should independently review a bank reconciliation where feasible?|A reviewer who did not initiate payments or prepare that reconciliation|The person whose own unreconciled payment is being checked|An unauthorised external reader|Anyone with an unverified email address|Independent review limits a worker’s ability to conceal their own error.
Keep an audit trail.|What should an approved exception to quotation requirements record?|The reason, authoriser, authority and supporting evidence|Only a note that the process was urgent|Only the chosen supplier’s preferred terms|A deletion of all original quotations|Documented exception reasoning supports review.
Verify receipt.|Which comparison helps establish whether an invoice corresponds to goods received?|Approved order, receiving record and invoice|Invoice colour, file name and mailing address alone|Supplier title and website logo|Only the eventual bank balance|Matching the three documents checks authorisation, delivery and charge.
"""),
        module('Interpret variances and govern corrections',
               'Explain a budget variance, test its cause and choose an authorised corrective step.', """
A variance compares actual with planned performance for the same scope and date. Use a sign convention and label whether a financial difference is favourable for the relevant measure. If an expense budget is NGN 300,000 and actual expense is NGN 360,000, actual exceeds budget by NGN 60,000 or 20 percent. First verify the period, definitions and accounting cutoff. [S110]

Separate volume, price and timing. Spending more on transport can arise from more trips, higher cost per trip or earlier billing. If a programme planned twelve trips at NGN 25,000 and delivered twelve at NGN 30,000, the difference comes from the unit cost. If it delivered fourteen, compare both components and check eligible service outcomes.

A favourable cost variance can still signal harm. Savings from cancelled interpreting support may worsen access and lower programme effectiveness. Compare costs alongside service delivery, access, complaint patterns and staffing effects. Ask those affected to validate the interpretation. If reporting rules have changed, recalculate where possible or explain the limitation. [S113] [S115]

Prioritise variances based on magnitude, recurrence, risks and exposure to conditions. Respond through the applicable delegation and funding agreement. Small periodic deviations can be investigated in routine review. A likely breach, suspected control failure or serious client impact may require prompt escalation. Keep the facts and allegations distinct and use designated channels. [S110] [S111]

Prepare a short exception report with budget, actual, units, explanation, uncertainty and recommended actions. Name the owner, approval limit and date to verify the remedy. Keep evidence and changes to the forecast together. Track whether the option preserves outcomes and satisfies the funding and control conditions. [S110] [S113]
""",
               'Travel was budgeted at NGN 300,000 and cost NGN 360,000. The same twelve trips took place and rates increased.',
               'Calculate the variance and draft an explanation and an authorised response.',
               'The cost exceeded budget by NGN 60,000, or 20 percent. Verify the rate and funding terms, then seek an authorised procurement or budget response.', """
Calculate expense variance.|Actual cost is NGN 360,000 against NGN 300,000 budget. What is the difference?|NGN 60,000 over budget|NGN 60,000 under budget|NGN 30,000 over budget|NGN 660,000 over budget|Subtract budget from actual and report the direction.
Interpret a percentage variance.|What percentage over budget is a NGN 60,000 excess on a NGN 300,000 baseline?|20 percent|16.7 percent|60 percent|120 percent over|Divide the excess by the original budget.
Check volume and price.|Twelve trips were planned and delivered, but the price per trip increased. Which factor explains the stated variance?|Unit price|Trip volume alone|A change in the number of interpreters|The printing schedule|Volume is unchanged and the per-trip cost differs.
Interpret underspend in context.|What should managers check when savings coincide with cancelled interpretation?|Whether reduced cost came with worse access or outcomes|Whether the expenditure figure can be omitted|Whether all savings should be rewarded automatically|Whether users should stop giving feedback|Lower cost may hide reduced quality or access.
Route a correction.|What belongs in a material variance response?|The verified cause, decisions needed, delegated owner and recheck date|An assumption that someone else will address it|A revised budget that conceals the original|A public accusation without verification|An accountable response documents facts and authorisation.
"""),
    ])
