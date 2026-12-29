---
name: documents-export
description: How to make PDFs, invoices, Excel and CSV files, imports and print pages that are correct, readable and safe. Use for reports, invoices, exports, imports and tickets.
---

# Documents, exports and imports

## PDF

| Way | Good for |
|---|---|
| HTML to PDF with a browser (Playwright, Puppeteer, Gotenberg) | Looks like the web, long texts, many languages. Heavy, runs in the background |
| Library (PDFKit, ReportLab, QuestPDF, iText with its licence) | Many equal documents, exact places, small and fast |
| Print page of the browser | Simple, free |

- Page size: A4 or Letter by country. Page numbers, repeated table heads, no cut rows (`break-inside: avoid`).
- Put fonts in, with all letters of the languages.
- HTML from people is escaped. The browser that makes PDFs may not open internal addresses or local files.
- Accessible PDF needs tags, language and title. Ask whether the law demands it.
- **Invoices** never change after sending: save the file and its data, corrections are new documents, numbers without gaps where the law says so. Many countries demand electronic formats (Peppol, XRechnung, Factur-X, India's e-invoice). The user or their tax adviser confirms.

## CSV and Excel

- CSV: UTF-8 with BOM for Excel, quotes doubled, dates as 2026-12-29. Comma or semicolon depends on the country. Excel removes leading zeros and turns long numbers, so for people make a real `.xlsx`.
- **Formula attack:** text that begins with `=`, `+`, `-`, `@` runs in Excel. Put `'` before it in exports of foreign text.
- Large: write row by row, in the background, link by mail that expires and checks the right. Same filters and rights as on the screen. Write down who exported personal data.

## Import

1. Template to download, or choose which column is which.
2. Read, show the first rows and **all** errors with line and reason. Save nothing yet.
3. Say: 940 new, 55 changed, 5 with errors. The person decides.
4. Save in parts with progress. The same file twice makes no duplicates (own key). Undo for the whole import.

Guess encoding and separator, but let people change it. Limits for size and rows.

## Check

Empty, one, 100,000 rows. Names like `=1+1`, `Łukasz`, emoji, very long. Sums in the file equal the screen. Open it in Excel, not only in code.
