# Gap assessment by control

Read alongside the [SoA](soa.md) and [scope assumptions](scope-decisions.md). An unanswered question is an evidence gap. Only the [sample exceptions](../reports/audit-findings.csv) represent failed exercise checks. The last column links each proposed action to a risk treatment for co-ordination.


## Organisation

| Ref | Gap or uncertainty | Proposed action | Plan |
|---|---|---|---|
| A.5.1 | Policy review date unknown | Ask the site director to approve the access rules and set a review date | T01 |
| A.5.2 | Approval cover unclear | Nominate a deputy and test an absence scenario | T01 |
| A.5.3 | Conflicting order permissions unchecked | Compare one invoice with its creator and approver | T07 |
| A.5.4 | TR03 remains incomplete | Ask the operations manager to follow up and confirm completion | T10 |
| A.5.5 | External escalation route untested | Walk through an incident with the duty manager | T08 |
| A.5.6 | No advisory contact confirmed | Check a relevant industry bulletin against the device inventory | T06 |
| A.5.7 | Threat selection criteria unclear | Trace one advisory to a documented priority decision | T06 |
| A.5.8 | No security gate demonstrated | Review the last ERP project decision before release | T07 |
| A.5.9 | Directory inventory not reconciled | Compare the directory export with named service owners | T01 |
| A.5.10 | Device use rules unconfirmed | Check a starter’s acknowledgement against the current policy | T06 |
| A.5.11 | Returns cannot be traced | Match a leaver to a device serial number and return receipt | T04 |
| A.5.12 | Payroll classification unknown | Classify a sample payslip and agree who may receive it | T04 |
| A.5.13 | Marking consistency unknown | Inspect a redacted export and its printed copy | T04 |
| A.5.14 | Transfer approval unclear | Trace one payroll transfer to an authorised recipient | T04 |
| A.5.15 | U02 has elevated rights but approval is unclear | Compare administrator duties with granted rights | T01 |
| A.5.16 | Account closure process untested | Trace a leaver from HR notice to account removal | T01 |
| A.5.17 | Reset checks unknown | Review a redacted recovery ticket for identity checks | T01 |
| A.5.18 | U03 has no linked role approval in the sample | Reconcile payroll access with current duties | T04 |
| A.5.19 | U04 remained active after expiry | Agree who withdraws supplier access at contract end | T05 |
| A.5.20 | No recovery commitment supplied | Compare the service schedule with the site recovery target | T12 |
| A.5.21 | Subcontractor visibility unclear | Map processing dependencies and their notification duties | T12 |
| A.5.22 | U04 was active 12 days after expiry | Withdraw expired access and verify the next renewal | T05 |
| A.5.23 | S1 gives no exit assurance | Test mailbox export and agree deletion responsibilities | T12 |
| A.5.24 | Missing logs could delay triage | Rehearse a case with an unavailable archive | T08 |
| A.5.25 | Severity decisions untested | Have two analysts classify the same sample event | T08 |
| A.5.26 | Response handover untested | Time a handover between shifts during the exercise | T08 |
| A.5.27 | Lessons may remain unassigned | Follow one exercise action to independent verification | T08 |
| A.5.28 | Custody trail unavailable | Record a sample transfer and verify its digest | T08 |
| A.5.29 | Manual records may diverge | Reconcile a paper batch record after a simulated outage | T09 |
| A.5.30 | BK01 missed the target by 96 minutes | Time each recovery stage and repeat the four-hour test | T03 |
| A.5.31 | Applicable obligations unconfirmed | Review processor commitments with the contract owner | T12 |
| A.5.32 | Entitlement count unverified | Compare deployed ERP seats with purchased rights | T07 |
| A.5.33 | Order approval history untested | Retrieve an approval for a sampled order | T07 |
| A.5.34 | Payroll retention basis unclear | Map payroll copies to approved retention periods | T04 |
| A.5.35 | Independent challenge missing | Appoint a reviewer outside the monitoring team | T08 |
| A.5.36 | No periodic compliance sample | Check a selection of exceptions against the access policy | T01 |
| A.5.37 | Recovery instructions untested | Ask a second operator to follow the runbook | T03 |

## People

| Ref | Gap or uncertainty | Proposed action | Plan |
|---|---|---|---|
| A.6.1 | Screening criteria unknown | Confirm role-specific checks with HR without collecting personal files | T04 |
| A.6.2 | Staff duties unverified | Check a redacted starter pack for accepted responsibilities | T04 |
| A.6.3 | TR03 lacks completion | Arrange catch-up training and verify attendance | T10 |
| A.6.4 | Escalation criteria unclear | Review a hypothetical disclosure with HR | T04 |
| A.6.5 | Role transfers untested | Compare previous and new rights after a transfer | T01 |
| A.6.6 | Vendor confidentiality terms unseen | Verify the terms cover support personnel before access | T05 |
| A.6.7 | S2 gives no home working safeguards | Check screen privacy and the approved payroll access route | T04 |
| A.6.8 | Reporting route untested | Send a benign exercise report and check acknowledgement | T10 |

## Physical safeguards

| Ref | Gap or uncertainty | Proposed action | Plan |
|---|---|---|---|
| A.7.1 | Room boundary unknown | Walk the route from reception to the server room | T11 |
| A.7.2 | Visitor access unverified | Reconcile one visit with an approved escort | T11 |
| A.7.3 | Key ownership unknown | Reconcile issued keys with the current duty list | T11 |
| A.7.4 | Door alarm response untested | Observe a scheduled alarm test and time escalation | T11 |
| A.7.5 | Heat escalation untested | Review an alarm exercise with the duty engineer | T11 |
| A.7.6 | Engineer supervision unclear | Trace a maintenance visit to its permit | T11 |
| A.7.7 | Printed payslip exposure unchecked | Review print collection during a payroll cycle | T04 |
| A.7.8 | Cooling layout unverified | Inspect rack clearance and airflow records | T11 |
| A.7.9 | S2 gives no custody history | Match each loan to an asset tag and return date | T06 |
| A.7.10 | Backup media handling unverified | Reconcile a recovery copy with its custody record | T03 |
| A.7.11 | Power resilience unconfirmed | Review the last planned load test and exceptions | T11 |
| A.7.12 | Cable exposure unknown | Inspect accessible cable runs for damage risks | T11 |
| A.7.13 | Return to service unchecked | Sample a service ticket for post-maintenance checks | T11 |
| A.7.14 | Erasure evidence unavailable | Trace a retired device to a verified erasure record | T06 |

## Technology

| Ref | Gap or uncertainty | Proposed action | Plan |
|---|---|---|---|
| A.8.1 | Fleet coverage unknown | Compare active devices against the management console | T06 |
| A.8.2 | U02 review age exceeds 90 days | Reauthorise necessary rights and remove excess privileges | T01 |
| A.8.3 | Payroll visibility untested | Check restricted fields with a dummy non-payroll role | T04 |
| A.8.4 | S3 gives no repository access list | Review write access and remove stale contributors | T07 |
| A.8.5 | U02 has no second factor | Require MFA and verify enrolment for all privileged accounts | T01 |
| A.8.6 | Peak demand untested | Compare peak dispatch volumes with available capacity | T02 |
| A.8.7 | Endpoint protection coverage unclear | Reconcile reporting devices with the asset list | T06 |
| A.8.8 | P01 exceeds its deadline by ten days | Resolve the overdue item and verify closure independently | T06 |
| A.8.9 | No deviation sample supplied | Compare an endpoint with its approved build | T06 |
| A.8.10 | Expired extracts unaccounted for | Review deletion records for an expired payroll cycle | T04 |
| A.8.11 | Masking untested | Check a dummy export for visible salary fields | T04 |
| A.8.12 | Unauthorised transfer controls untested | Use a dummy payroll file to check transfer restrictions | T04 |
| A.8.13 | BK03 lacks verified integrity | Repeat the restore and reconcile all sample batches | T03 |
| A.8.14 | Alternate scheduling route untested | Exercise the fallback and time the return to service | T02 |
| A.8.15 | L01 holds only 30 of 90 days | Restore coverage and retrieve a record at the required age | T08 |
| A.8.16 | L03 retrieval has no test result | Retrieve a sample event and trace its alert review | T08 |
| A.8.17 | Clock drift unknown | Compare two source timestamps with a trusted time reference | T08 |
| A.8.18 | Utility access unverified | Review elevated tool use against approved duties | T01 |
| A.8.19 | Installation rights unclear | Match a recent installation with approval | T06 |
| A.8.20 | Gateway rules unverified | Review permitted support routes against current need | T05 |
| A.8.21 | Supplier network duties unclear | Confirm incident and availability commitments | T05 |
| A.8.22 | Production boundary unverified | Compare the support route with the approved network diagram | T05 |
| A.8.23 | Filtering coverage unknown | Review policy outcomes using a benign test page | T10 |
| A.8.24 | Payroll key responsibilities unclear | Confirm storage and transfer protections with the data owner | T04 |
| A.8.25 | S3 gives no release process | Trace the exporter from request through testing to release | T07 |
| A.8.26 | ERP purchase requirements unseen | Check security criteria in a purchase decision | T07 |
| A.8.27 | Trust boundaries undocumented | Map how the exporter passes order data to dispatch | T07 |
| A.8.28 | S3 gives no review record | Review input handling and error paths with the maintainer | T07 |
| A.8.29 | Acceptance coverage unclear | Test malformed orders and reconcile expected outcomes | T07 |
| A.8.30 | S4 leaves supplier authorship unresolved | Obtain the work order and identify who builds extensions | T12 |
| A.8.31 | Environment separation untested | Check test credentials cannot update live orders | T07 |
| A.8.32 | No change tickets supplied | Sample three approvals and rollback tests | T07 |
| A.8.33 | Live order data use unclear | Confirm a test dataset contains fictional orders | T07 |
| A.8.34 | Test interruption risk unknown | Agree a test window and stop conditions with dispatch | T07 |
