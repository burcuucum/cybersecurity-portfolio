# How the operating model changes seven decisions

Northfield Foods is fictional. I added four assumptions to the [original scope](../reports/isms-scope.md) to explore what would change at a small packaging site. None comes from the Ubuntu lab or the Azure exercise.

| Assumption | What I added | What remains unknown |
|---|---|---|
| S1 · Email | The site buys hosted mailboxes as a cloud subscription for A10. | Contract terms, export tests and deletion arrangements |
| S2 · Payroll | A payroll officer works from home on Fridays using a company laptop taken off site. | Device safeguards, custody records and remote access controls |
| S3 · Dispatch | The IT team maintains a short script in a shared repository. It converts ERP orders into dispatch files. | Permissions, code quality and release controls |
| S4 · Supplier | The ERP supplier provides support and can quote for changes. | Whether any bespoke development has actually been commissioned |

## Decisions

| Ref | Proposal | Reason and next test |
|---|---|---|
| A.5.23 | Include | S1 makes the site dependent on a cloud provider. Ask Procurement how the site could retrieve its mail if the contract ended. |
| A.6.7 | Include | S2 moves payroll work outside the office. Check how the officer connects and keeps salary data private. |
| A.7.9 | Include | The laptop in S2 leaves the premises. Verify custody even if no payroll files are stored locally. |
| A.8.4 | Include | Anyone who can alter the S3 repository could affect dispatch. Review write and approval rights separately. |
| A.8.25 | Include | Changes to the S3 exporter can disrupt deliveries. Follow one change from request to rollback planning. |
| A.8.28 | Include | A malformed order could produce a misleading dispatch file. Review validation and test rejection of incomplete orders. |
| A.8.30 | Open | S4 establishes support only. Obtain the statement of work, purchase orders and deliverables. Include if a third party builds software for the site. Consider exclusion only after checking all suppliers and documenting the boundary. |

If the assumptions change, reopen the affected decisions. Removing S3 alone would not justify excluding development controls without checking for other code. No approval or operating effectiveness is implied.
