# Governance for this automation

- **Environment strategy:** developer environment → test → production; flows only in **solutions** with connection references.
- **DLP policy:** SharePoint, Outlook, Teams, Approvals, AI Builder in the *Business* group; social / consumer connectors blocked.
- **Ownership:** flow owner = AP team lead, co-owner = IT; service account for the shared mailbox connection.
- **Monitoring:** failed runs → Teams (Catch scope); weekly KPI card (flow 3); Power Platform admin center analytics.
- **GDPR:** invoices contain personal data of sole traders → retention in the library 7 years (BAO), access only Finance.
- **AI Builder:** extraction is checked by rules (PO match, confidence < 0.8 → manual check) – a person approves everything outside the tolerance.
