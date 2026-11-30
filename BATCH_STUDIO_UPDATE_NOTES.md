# Batch Studio and Customer Profile update

## What's changed
- Batch Studio now retains the uploaded feature rows in the browser after prediction.
- Batch results include high/watch/lower counts, average estimated default probability, high-risk share, and processed-row count.
- Added batch-specific charts: risk-band pie chart, row-level default-probability line chart, age-band bar chart, and six-period aggregate bill-versus-payment chart.
- The customer results table displays the original CSV row reference and links each result to the exact assessment ID returned by the backend.
- Customer profiles now show the available age, sex code, education code, marital-status code, credit limit and six-period repayment details. They explicitly state that names/contact details are not present in this dataset.
- Fixed reviewer notes to use controlled state and pass the note state into the profile component.
- Improved CSV parsing to support quoted fields, BOM headers, blank-row filtering and the 500-row limit.

## Data limitation
The supplied UCI Default of Credit Card Clients dataset does not contain real customer names, phone numbers or email addresses. CredGuard therefore uses assessment IDs and imported CSV row numbers; it does not fabricate personal identities.

## Validation
The source files were updated. A frontend production build could not be completed in this environment because dependency installation did not finish within the available execution time. Run `npm install` and `npm run build` from `frontend/` on your Windows machine before deployment.
