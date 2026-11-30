# Final CA4 Submission Checklist

## Before implementation evidence
- [ ] Attach proof of faculty approval for the selected project.
- [ ] Confirm the UCI dataset source and its Taiwan 2005 vintage.

## Notebook and ML
- [ ] Create and activate the Python 3.12 virtual environment.
- [ ] Install `requirements.txt` and verify `sklearn.__version__ == '1.6.1'`.
- [ ] Run all 33 notebook sections top-to-bottom without errors.
- [ ] Confirm stratified train/validation/test sizes and class ratios.
- [ ] Confirm preprocessing and feature selection are fitted inside training folds only.
- [ ] Review baseline and individual-model validation metrics.
- [ ] Review cross-validation, learning curve and CV-vs-validation comparison.
- [ ] Review RandomizedSearchCV best parameters and score.
- [ ] Review at least four ensemble approaches and model diversity matrices.
- [ ] Review permutation importance and false-positive/false-negative analysis.
- [ ] Confirm final model selection uses training CV, not test results.
- [ ] Confirm complete `model_pipeline.joblib` export and reload check.
- [ ] Confirm all JSON artifacts listed in README exist.
- [ ] Record only actual final test metrics in the report.

## Backend and frontend
- [ ] Start FastAPI and verify `/health` reports dataset loaded and model loaded.
- [ ] Check `/docs`, `/analytics`, `/analytics/quality`, `/model/comparison`, `/model/diagnostics`.
- [ ] Verify `/predict` with synthetic data and verify invalid input returns 422.
- [ ] Verify `/predict/batch` with a small synthetic CSV and export results.
- [ ] Verify `/explain` sensitivity probes and explain that they are not SHAP.
- [ ] Verify Review Queue status changes and audit CSV export.
- [ ] Start the React frontend and check all navigation modules.
- [ ] Verify charts are populated from the real backend/data artifacts.
- [ ] Verify 3D experience interaction works in the browser.
- [ ] Verify customer assessment and batch scoring end-to-end.
- [ ] Run `npm run build` successfully.
- [ ] Run `pytest backend/tests -q` successfully.

## Report and viva
- [ ] Complete all 31 report sections in the DOCX/Markdown template.
- [ ] Include actual data-quality counts and actual model metrics.
- [ ] Add screenshots from your own running app (not mockups).
- [ ] Explain precision, recall, F1, ROC-AUC, PR-AUC and confusion matrix.
- [ ] Explain train/validation/test, CV, tuning and leakage prevention.
- [ ] Explain bagging, boosting, voting, stacking and diversity.
- [ ] Explain permutation importance and sensitivity probe limitations.
- [ ] Explain FP/FN, calibration diagnostic and exploratory subgroup review.
- [ ] Explain why the system is not valid for current Indian lending decisions.
- [ ] Attach actual deployment URLs only if deployed and tested.
- [ ] Be ready to explain your own implementation and technical decisions.
