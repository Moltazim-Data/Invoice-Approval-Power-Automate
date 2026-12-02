# Test cases

| # | Input | Expected result | Simulator test |
|---|---|---|---|
| T1 | invoice = PO amount, €1,200 | Match → Auto-approved, no approval sent | `test_exact_match_small_amount_auto_approved` |
| T2 | invoice €30 below PO of €1,800 (1.7 %) | Within tolerance → Auto-approved | `test_tolerance` |
| T3 | invoice €60 above PO of €5,000 (1.2 %, but > €50) | Price difference → approval | `test_tolerance` |
| T4 | invoice = PO, €7,500 | Match but > €5,000 → approval by department head | `test_large_amount_needs_approval` |
| T5 | invoice +12 % | Clarify with supplier | `test_big_difference_goes_to_supplier` |
| T6 | invoice without PO number | Clarify with purchasing | `test_no_po` |
| T7 | PDF that AI Builder cannot read | Catch scope → Teams message, mail moved to *Manual check* | manual test in the flow |
| T8 | approval not answered for 2 days | reminder in Teams | manual test (flow 2) |
| T9 | discount deadline in 3 days, still waiting | adaptive card to CFO | manual test (flow 2) |
