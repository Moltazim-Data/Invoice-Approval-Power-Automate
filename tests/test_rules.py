import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "simulator"))
import rules  # noqa: E402

PO = {"PO-1": {"PONumber": "PO-1", "AmountNet": "1200", "Approver": "a@x"},
      "PO-2": {"PONumber": "PO-2", "AmountNet": "1800", "Approver": "a@x"},
      "PO-3": {"PONumber": "PO-3", "AmountNet": "5000", "Approver": "a@x"},
      "PO-4": {"PONumber": "PO-4", "AmountNet": "7500", "Approver": "head@x"}}


def inv(po, amount):
    return {"InvoiceNumber": "RE-1", "PONumber": po, "AmountNet": str(amount), "InvoiceDate": "2026-11-10", "DiscountDays": "14"}


def test_exact_match_small_amount_auto_approved():
    r = rules.decide(inv("PO-1", 1200), PO)
    assert r["MatchResult"] == "Match" and r["Status"] == "Auto-approved"


def test_tolerance():
    assert rules.decide(inv("PO-2", 1770), PO)["Status"] == "Auto-approved"          # -30 €, 1.7 %
    assert rules.decide(inv("PO-3", 5060), PO)["MatchResult"] == "Price difference"  # +60 € > 50 €


def test_large_amount_needs_approval():
    r = rules.decide(inv("PO-4", 7500), PO)
    assert r["Status"] == "Waiting for approval" and r["Approver"] == "head@x"


def test_big_difference_goes_to_supplier():
    assert rules.decide(inv("PO-1", 1350), PO)["Status"] == "Clarify with supplier"


def test_no_po():
    assert rules.decide(inv("", 900), PO)["Status"] == "Clarify with purchasing"


def test_discount_deadline():
    assert rules.decide(inv("PO-1", 1200), PO)["DiscountDeadline"] == "2026-11-24"


def test_sample_run():
    s, res = rules.run()
    assert s["invoices"] == 50 and s["auto_approved"] + s["to_approver"] + s["clarify_supplier"] + s["clarify_purchasing"] == 50
