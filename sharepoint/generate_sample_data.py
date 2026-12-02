"""Sample data for the SharePoint lists: purchase orders and incoming invoices (fictional SME, Vienna)."""
import csv
import pathlib
import random

random.seed(5)
ROOT = pathlib.Path(__file__).resolve().parent
suppliers = ["Holz & Co GmbH", "Elektro Maier", "Büro Direkt", "Verpackung Wien", "IT Service Huber", "Reinigung Plus"]
managers = {"Production": "anna.gruber@donaumarkt.example", "IT": "lukas.huber@donaumarkt.example",
            "Office": "sarah.wolf@donaumarkt.example", "Logistics": "david.moser@donaumarkt.example"}
pos, invoices = [], []
for i in range(1, 61):
    dept = random.choice(list(managers))
    amount = round(random.uniform(150, 9000), 2)
    pos.append({"PONumber": f"PO-2026-{i:04d}", "Supplier": random.choice(suppliers), "Department": dept,
                "Approver": managers[dept], "AmountNet": amount, "Status": "Open"})
for j, po in enumerate(random.sample(pos, 50), 1):
    r = random.random()
    if r < 0.6:   diff = 0                                     # exact match
    elif r < 0.8: diff = round(po["AmountNet"] * random.uniform(-0.015, 0.015), 2)   # small difference
    else:         diff = round(po["AmountNet"] * random.uniform(0.03, 0.12), 2)      # price difference
    po_ref = po["PONumber"] if random.random() > 0.06 else ""                       # some invoices without PO
    invoices.append({"InvoiceNumber": f"RE-{1000 + j}", "Supplier": po["Supplier"], "PONumber": po_ref,
                     "AmountNet": round(po["AmountNet"] + diff, 2), "InvoiceDate": f"2026-11-{random.randint(1, 28):02d}",
                     "PaymentTermsDays": 30, "DiscountPercent": 2, "DiscountDays": 14})
for name, rows in [("PurchaseOrders.csv", pos), ("Invoices_sample.csv", invoices)]:
    with open(ROOT / name, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
print(len(pos), "POs,", len(invoices), "invoices")
