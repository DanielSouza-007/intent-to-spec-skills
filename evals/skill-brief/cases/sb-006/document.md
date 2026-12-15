=== FILE: README.md ===
# invoice-sorter

Sorts invoice PDFs into one folder per month.

## Requires
- `pdftotext`, from the poppler tools.
- Nothing else: no account and no network.

## What it does
- Reads the invoice date from each PDF in the folder you name.
- Moves each file into a `YYYY-MM` folder next to it.

## What it does not do
- It does not delete any file.
- It does not read scanned images.

## Remove it
Delete the `invoice-sorter` folder from `.claude/skills/`.

=== FILE: SKILL.md ===
---
name: invoice-sorter
description: Sorts invoice PDFs in a folder into one folder per month. Use when the user asks to sort or file invoices.
allowed-tools: Bash(pdftotext:*), Bash(mv:*)
---

# Invoice sorter

1. Ask which folder holds the invoices.
2. For each PDF, run `pdftotext` and find the invoice date.
3. Move the file into the `YYYY-MM` folder for that date. Skip files with no date and list them.

Example: an invoice dated 2026-10-05 goes into `2026-10/`.

=== FILE: CHANGELOG.md ===
# Changelog

## 1.2.0 - 2026-03-14
- Lists the files it skipped.

## 1.1.0 - 2026-01-10
- Reads two-digit years.

## 1.0.0 - 2025-08-02
- First version.

=== FILE: examples/sample-run.md ===
# Sample run

Run on 2026-11-02 against a test folder.

- `acme-0412.pdf`, invoice date 2026-09-30, moved to `2026-09/`.
- `northwind-77.pdf`, due 2026-12-15, invoice date 2026-10-31, moved to `2026-10/`.

=== FILE: LICENSE ===
MIT License

Copyright (c) 2026 Example Author
