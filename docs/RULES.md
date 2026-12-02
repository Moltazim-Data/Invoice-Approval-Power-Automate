# Business rules (agreed with Finance)

| # | Rule | Value | In the flow | In the simulator |
|---|---|---|---|---|
| 1 | Invoice must reference a PO, otherwise purchasing clarifies | – | `varMatch = 'No PO'` | `decide()` |
| 2 | Tolerance for small differences (rounding, freight) | ≤ 2 % **and** ≤ €50 | `varTolerancePct`, `varToleranceEur` | `TOLERANCE_PCT`, `TOLERANCE_EUR` |
| 3 | Touchless approval | match/tolerance **and** ≤ €5,000 net | `varAutoApproveLimit` | `AUTO_APPROVE_LIMIT` |
| 4 | Big price difference → ask the supplier, not the approver | > 10 % | condition in flow 1 | `SUPPLIER_CLARIFY_PCT` |
| 5 | Approver | department head from the PO | approval step | `Approver` |
| 6 | Reminder | after 2 working days | flow 2 | – |
| 7 | Skonto protection | escalate to CFO 3 days before the discount deadline (invoice date + 14 days) | flow 2 | `DiscountDeadline` |

Changing a value = change it in **both** places and run `pytest` (the tests use the same sample data).
