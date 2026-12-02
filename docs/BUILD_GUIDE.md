# Build guide (Microsoft 365 / Power Automate)

**Needed:** Microsoft 365 account with SharePoint, Outlook (shared mailbox), Teams; Power Automate with **AI Builder** credits (trial is enough); a Power Platform **developer environment**.

| Step | What | Time |
|---|---|---|
| 1 | SharePoint site *Finance*: lists from `sharepoint/LISTS.md` (import `PurchaseOrders.csv`), library *Invoices* | 20 min |
| 2 | Create a **solution** *Invoice Automation* in the developer environment → all flows and **connection references** inside it (ALM-ready) | 5 min |
| 3 | Flow 1 from `flows/01_invoice_intake.yaml` – trigger, AI Builder, matching, approval, Try/Catch scopes | 60–90 min |
| 4 | Test with 3 PDFs: exact match (→ auto-approved), +5 % difference (→ approval), no PO (→ purchasing) | 20 min |
| 5 | Flows 2 and 3 (`02_…`, `03_…`) | 30 min |
| 6 | Run the test cases in `docs/TEST_CASES.md`, take screenshots (flow, run history, Teams approval, SharePoint list) → `screenshots/` | 20 min |
| 7 | Export the solution (managed) → add the .zip to this repo | 5 min |

**Tips:** rename every action (e.g. `Get_PO`), use *Compose* for every calculated value (easy debugging in the run history), keep secrets in connection references, never in the flow.
