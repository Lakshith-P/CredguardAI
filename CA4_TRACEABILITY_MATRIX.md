# CA4 Requirements Traceability Matrix — CredGuard AI

This matrix follows the supplied `CSB305_CA4_ML_Final_Project.docx.pdf`. **Implemented** means source code/notebook/documentation is present. **Run evidence pending** means the student must execute and verify it before claiming completion.

| CA4 task | Required evidence | CredGuard AI evidence | Status after source update |
|---|---|---|---|
| 1. Problem definition (criteria 1–4) | Problem, stakeholders, ML type, target, success criteria | Notebook sections 1–2; PROJECT_BRIEF.md | Source present; faculty approval evidence to attach |
| 2. Dataset selection (criteria 5–9) | Credible source, suitability, schema, feature types, limitations | UCI source citation; dataset CSV/XLS; notebook section 3 | Source present; verify dataset file |
| 3. Data quality (criteria 10–14) | Shape/types, missing, duplicates, invalids, target, before/after rows | Notebook sections 6–8; `artifacts/data_quality.json`; Data quality UI | Run notebook to generate values |
| 4. EDA (criteria 15–19) | Target, feature distributions, relationships, correlation, domain plots and interpretations | Notebook section 9: target, numeric/categorical, heatmap, target relationships, repayment profile and outlier review | Run notebook and interpret outputs |
| 5. Preprocessing (criteria 20–28) | X/y, train/validation/test, fixed seed, impute, encode, scale, leakage prevention | Stratified 60/20/20 split; ColumnTransformer; preprocessing and feature selection inside CV pipeline | Run notebook |
| 6. Feature engineering/selection (criteria 29–33) | Derived features, ID removal, transformations, justified selection | Six-month bill/payment aggregates; ID excluded; SelectKBest(f_classif) fitted within pipeline | Run notebook and inspect metadata |
| 7. Baseline (criteria 34–36) | Appropriate baseline and metrics | DummyClassifier prior baseline evaluated on validation | Run notebook |
| 8. Multiple algorithms (criteria 37–40) | At least four algorithms and comparison | Logistic Regression, Decision Tree, Random Forest, SVM, KNN, AdaBoost, Gradient Boosting | Run notebook |
| 9. Evaluation (criteria 41–44) | Accuracy, precision, recall, F1, ROC-AUC, PR-AUC, confusion matrix | Validation comparison; final test metrics, confusion matrix, ROC/PR curves | Run notebook; use measured results |
| 10. Cross-validation (criteria 45–48) | Suitable CV and stability | Stratified 5-fold CV with mean/std F1, ROC-AUC, PR-AUC | Run notebook |
| 11. Hyperparameter tuning (criteria 49–54) | Grid/RandomizedSearchCV and best params | RandomizedSearchCV for Random Forest, training-only CV PR-AUC | Run notebook |
| 12. Ensembles (criteria 55–59) | Four approaches, RF, two boosting, voting/stacking | Random Forest, Extra Trees, AdaBoost, Gradient Boosting, Soft Voting, Stacking | Run notebook |
| 13. Diversity (criteria 60–63) | Algorithm diversity, error correlation/disagreement | Validation error-correlation and disagreement matrices for four ensemble members | Run notebook |
| 14. Explainability (criteria 64–68) | Model/permutation importance; plain-language caveat; SHAP/LIME if feasible | Permutation importance JSON; local median-replacement sensitivity API; no causal claims | Run notebook |
| 15. Error analysis (criteria 69–73) | Incorrect predictions, FP/FN and patterns | Validation FP/FN inspection; final test FP/FN counts and subgroup diagnostic | Run notebook |
| 16. Final selection (criteria 74–76) | Evidence-based choice incl. complexity/generalisation | Candidate selection by mean training CV PR-AUC with validation gap, complexity and interpretability review; test kept distinct | Run notebook; justify in report |
| 17. Persistence (criteria 77–81) | Complete preprocessing+model pipeline, reload verify, version | `models/model_pipeline.joblib`; reload check; metadata includes sklearn version and selected transformed features | Run notebook; verify artifact |
| 18. Backend API (criteria 82–89) | Saved model load, /health, /predict, JSON, probability, validation/errors | FastAPI `backend/app.py`; `/health`, `/predict`, `/predict/batch`, `/explain`; graceful model-load error | Start API and test |
| 19. UI (criteria 90–96) | Dashboard, form, real API prediction, model info; no static-only | React/Vite dashboard, assessment form, model lab, 3D experience | Run frontend and verify |
| 20. Integration (criteria 97–100) | End-to-end request, success and invalid-input handling | React calls FastAPI; Pydantic validation; API contract tests | Run end-to-end test |
| 21. Deployment (criteria 101–104) | Deploy where feasible, URLs and prediction | Dockerfiles + Compose deployment path; cloud deployment guide | Local container build and/or cloud deploy still required |
| 22. Reproducibility (criteria 105–111) | Git, requirements, README, seeds, paths, structure | Fixed random state, pinned sklearn, README, tests, folder structure, no absolute data paths | Verify local setup; initialize Git if not already |
| 23. Business interpretation (criteria 112–116) | Meaning, users, risks, future and readiness | Notebook/report sections; governance UI; limitations and safeguards | Complete report with actual results |

## 33 required notebook sections

All 33 headings are present in `notebooks/final_ml_project.ipynb`, matching the source brief: project objective; problem; dataset; imports; loading; inspection; data quality; cleaning; EDA; feature engineering; feature selection; split; preprocessing; baseline; multiple models; evaluation; CV; tuning; ensembles; diversity; explainability; error analysis; selection; final pipeline; export; reload; architecture; backend; frontend integration; findings; limitations; future work; conclusion.

## Required report structure

`reports/CA4_PROJECT_REPORT_TEMPLATE.md` contains all 31 sections from the CA4 brief. Replace bracketed placeholders only after execution.

## Final rule

Do not mark runtime-dependent items complete until the notebook runs, model artifact reloads, API works, frontend build passes, end-to-end prediction succeeds and report evidence is captured.
