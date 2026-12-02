# SharePoint lists (site: *Finance*)

## PurchaseOrders
| Column | Type | Note |
|---|---|---|
| PONumber | Single line (Title, renamed) | unique, indexed |
| Supplier | Single line | |
| Department | Choice | Production, IT, Office, Logistics |
| Approver | Person | department head |
| AmountNet | Currency (EUR) | |
| Status | Choice | Open, Invoiced, Closed |

Import: *New list → From CSV* → `PurchaseOrders.csv`.

## Invoices (log of every incoming invoice)
| Column | Type | Note |
|---|---|---|
| InvoiceNumber | Single line (Title) | unique |
| Supplier | Single line | from AI Builder |
| PONumber | Single line | from AI Builder (or empty) |
| AmountNet | Currency | from AI Builder |
| InvoiceDate | Date | |
| DiscountDeadline | Date | InvoiceDate + 14 days (calculated in the flow) |
| MatchResult | Choice | Match, Within tolerance, Price difference, No PO |
| Status | Choice | Auto-approved, Waiting for approval, Approved, Rejected, Clarify with supplier, Paid |
| Approver | Person | |
| ApprovedOn | Date and time | |
| PDF | Hyperlink | link to the file in the *Invoices* document library |
| FlowRunId | Single line | for troubleshooting |

Document library **Invoices** with folders per month (`2026-11`).
