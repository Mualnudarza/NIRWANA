---
disable-model-invocation: true
name: "INVOICE-ORGANIZER"
description: "Automatically organizes invoices and receipts for accounting and tax preparation by extracting dates, vendors, and amounts."
---

# Invoice Organizer

Automatically organizes invoices, receipts, and financial documents for accounting and tax preparation.

## When to Use This Skill
- Organizing monthly/annual expense invoices and receipts.
- Categorizing documents by vendor, date, payment status, or tax year.
- Standardizing filename formats across messy financial files.

## Workflow
1. Identify target invoice directory.
2. Extract vendor, invoice number, date, amount, and currency.
3. Rename to standardized format: `YYYY-MM-DD_[Vendor]_[InvoiceNumber]_[Amount].[ext]`.
4. Sort into categorized folders (`Year/Category/Vendor`).
5. Generate reconciliation summary table in markdown or CSV.
