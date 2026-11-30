# CredGuard AI — Colorful Editorial UI Redesign

This update applies the supplied reference video's colorful editorial direction across the existing application while preserving the current React page structure, API calls, charts, assessment flows, batch upload, review queue, and governance content.

## Visual direction
- Bright ivory canvas with lavender, violet, pink, and warm-orange accents
- Rounded cards, softer shadows, gradient hero surfaces, and clearer type hierarchy
- More expressive 3D experience scene colors
- Responsive layouts retained through the existing breakpoints

## Dataset provenance
The included project dataset is `dataset/default_of_credit_card_clients.csv` (with the original XLS workbook alongside it). The project identifies its source as the **UCI Machine Learning Repository — Default of Credit Card Clients**, with historical Taiwan data from 2005. Do not describe it as a Kaggle-origin dataset unless you separately document the exact Kaggle listing and verify that it is the same dataset/version. A Kaggle mirror is not the same as the original source.

## What this update does not change
- No model training logic, preprocessing, model artifacts, backend routes, or API payloads were changed.
- This is a frontend styling pass, not a claim that model training, API integration, or production deployment has been newly verified.

## Run
Use the existing `RUN_LOCAL_WINDOWS.bat` at the project root, or follow the README instructions. The frontend build was not verified in this environment because dependency installation did not complete within the available execution window.
