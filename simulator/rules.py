"""The business rules of the invoice flow as plain Python – the same logic as the Power Automate conditions,
so the rules can be tested on sample data before the flow is built (and kept in sync with docs/RULES.md)."""
import csv
import datetime as dt
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
TOLERANCE_PCT, TOLERANCE_EUR = 0.02, 50.0      # auto-accept small differences (rounding, freight)
AUTO_APPROVE_LIMIT = 5000.0                    # above this, a person approves even if the invoice matches
SUPPLIER_CLARIFY_PCT = 0.10                    # above this difference, ask the supplier instead of approving
MANUAL_MINUTES = 6                             # assumption: manual check per invoice today


def decide(inv: dict, pos: dict) -> dict:
    po = pos.get(inv["PONumber"])
    amount = float(inv["AmountNet"])
    discount_deadline = dt.date.fromisoformat(inv["InvoiceDate"]) + dt.timedelta(days=int(inv["DiscountDays"]))
    base = {"InvoiceNumber": inv["InvoiceNumber"], "DiscountDeadline": discount_deadline.isoformat()}
    if po is None:
        return {**base, "MatchResult": "No PO", "Status": "Clarify with purchasing", "Approver": "purchasing@donaumarkt.example"}
    diff = amount - float(po["AmountNet"])
    pct = abs(diff) / float(po["AmountNet"])
    if diff == 0:
        match = "Match"
    elif pct <= TOLERANCE_PCT and abs(diff) <= TOLERANCE_EUR:
        match = "Within tolerance"
    else:
        match = "Price difference"
    if match == "Price difference" and pct > SUPPLIER_CLARIFY_PCT:
        return {**base, "MatchResult": match, "Difference": round(diff, 2), "Status": "Clarify with supplier", "Approver": po["Approver"]}
    if match != "Price difference" and amount <= AUTO_APPROVE_LIMIT:
        return {**base, "MatchResult": match, "Difference": round(diff, 2), "Status": "Auto-approved", "Approver": None}
    return {**base, "MatchResult": match, "Difference": round(diff, 2), "Status": "Waiting for approval", "Approver": po["Approver"]}


def run():
    pos = {p["PONumber"]: p for p in csv.DictReader(open(ROOT / "sharepoint" / "PurchaseOrders.csv", encoding="utf-8"))}
    invoices = list(csv.DictReader(open(ROOT / "sharepoint" / "Invoices_sample.csv", encoding="utf-8")))
    results = [decide(i, pos) for i in invoices]
    n = len(results)
    count = lambda s: sum(r["Status"] == s for r in results)
    summary = {"invoices": n, "auto_approved": count("Auto-approved"), "to_approver": count("Waiting for approval"),
               "clarify_supplier": count("Clarify with supplier"), "clarify_purchasing": count("Clarify with purchasing"),
               "touchless_rate": round(count("Auto-approved") / n, 3),
               "manual_minutes_saved": count("Auto-approved") * MANUAL_MINUTES}
    return summary, results


if __name__ == "__main__":
    s, res = run()
    for r in res[:8]:
        print(r)
    print(s)
