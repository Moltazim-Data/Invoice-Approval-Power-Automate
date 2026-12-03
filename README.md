# Invoice Approval Automation – Power Automate + AI Builder

[![tests](https://github.com/Moltazim-Data/invoice-approval-power-automate/actions/workflows/tests.yml/badge.svg)](https://github.com/Moltazim-Data/invoice-approval-power-automate/actions/workflows/tests.yml) ![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)

> Practice project: automating supplier invoices for an SME in Vienna with **Microsoft Power Automate**. Invoices arrive in a shared mailbox → **AI Builder** reads them → they are matched against the purchase order in **SharePoint** → small, matching invoices are approved automatically, everything else goes to the right approver in **Teams/Outlook** → reminders protect the **Skonto** (cash discount).

**Why this process?** My [process mining case study](https://github.com/Moltazim-Data/process-mining-purchase-to-pay) showed that 24 % of invoices get blocked and about €30,000 of cash discount is lost on blocked invoices. This automation is the fix it recommended: a tolerance rule plus a fast approval and escalation path.

## Flow overview
```mermaid
flowchart TD
  A[E-mail with PDF<br/>shared mailbox] --> B[Save PDF to SharePoint]
  B --> C[AI Builder<br/>invoice extraction]
  C --> D{Match with PO<br/>SharePoint list}
  D -->|no PO| E[Purchasing clarifies]
  D -->|difference > 10 %| F[Clarify with supplier]
  D -->|match / ≤ 2 % & ≤ €50<br/>and ≤ €5,000| G[Auto-approved]
  D -->|otherwise| H[Approval in Teams/Outlook<br/>department head]
  H --> I[Status + log in SharePoint]
  G --> I
  J[Daily flow 07:30] -->|2 days waiting| K[Reminder]
  J -->|Skonto deadline in 3 days| L[Escalation to CFO]
  M[Weekly flow] --> N[KPI card in Teams]
```

## Contents
| Folder | Content |
|---|---|
| `flows/` | specifications of the 3 cloud flows: actions, expressions (`if`, `addDays`, `ticks`…), Try/Catch error handling, settings |
| `sharepoint/` | list design + sample data (60 POs, 50 invoices) |
| `simulator/rules.py` | the **same business rules in Python**, to test the logic on sample data before building the flow |
| `docs/` | business rules, build guide, 9 test cases, governance (environments, DLP, ALM with solutions, monitoring, GDPR) |
| `tests/` | 7 pytest tests for the rules |

## Rule test on the sample data (50 invoices)
| Result | Invoices |
|---|---|
| Auto-approved (touchless) | 15 (30 %) |
| To approver | 29 |
| Clarify with supplier (> 10 % difference) | 1 |
| Clarify with purchasing (no PO) | 5 |
| Manual checking time saved | ≈ 90 min per 50 invoices (assumption: 6 min per invoice) |

The touchless rate depends mainly on the €5,000 auto-approval limit. In the sample data many invoices are above it, so raising the limit is a business decision for Finance.

![Rule outcomes on 50 sample invoices](docs/rule_outcomes.png)

## Build status
✅ process design, rules, flow specifications, test cases, rule engine with tests
⏳ flows built in a Microsoft 365 developer environment – screenshots and the exported solution will be added in `screenshots/` and `solution/`

## Run the rule tests
```bash
python sharepoint/generate_sample_data.py
python simulator/rules.py
pytest -q
```

**Tech:** Power Automate (cloud flows, Approvals, expressions) · AI Builder (invoice processing) · SharePoint · Teams adaptive cards · Outlook · Python (rule simulator) · pytest

## License
MIT – see [LICENSE](LICENSE). Sample data only.

---

### 🇩🇪 Kurzfassung
Übungsprojekt Power Automate: Automatisierte Eingangsrechnungsprüfung. Rechnungen aus einem Postfach werden mit AI Builder ausgelesen, mit der Bestellung in SharePoint abgeglichen und bei Übereinstimmung (Toleranz ≤ 2 % und ≤ 50 €, bis 5.000 €) automatisch freigegeben; alles andere geht per Teams/Outlook an die zuständige Führungskraft. Erinnerungen und Eskalation sichern das Skonto. Mit Flow-Spezifikationen, Regeln, Testfällen, Governance (Umgebungen, DLP, Lösungen) und einem Python-Simulator der Regeln.

**Author:** Abdelhamid Moltazim · Vienna
