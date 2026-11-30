# CredGuard AI — CA4 Technical Project Report

**Course:** CSE305 Machine Learning Fundamentals  
**Assessment:** CA4 Final Project · 30 marks  
**Student:** [Enter your name and ID]  
**Faculty approval:** [Enter approval date/reference]  
**Report date:** [Enter date]

> Complete all bracketed fields after executing the notebook and application. Do not invent or estimate model metrics. The dataset is historical Taiwan credit-card data (2005); this prototype is not calibrated for Indian lending or production credit decisions.

## 1. Project Title
CredGuard AI — Explainable Machine Learning-Based Credit Default Risk Prediction and Review System.

## 2. Abstract
[Summarise the problem, dataset, ML approach, selected model, actual test metrics, application architecture and limitations. Insert only measured results from `artifacts/test_metrics.json`.]

## 3. Problem Statement
[Describe next-month credit-card default classification as an academic decision-support problem. Explain why class imbalance and false negatives matter.]

## 4. Objectives
- Build a reproducible binary classification workflow.
- Compare multiple individual and ensemble classifiers.
- Evaluate using complementary classification metrics and cross-validation.
- Persist the full preprocessing and prediction pipeline.
- Expose inference through a validated API and interactive frontend.
- Communicate uncertainty, limitations and human-review requirements.

## 5. Domain and Real-World Context
[Explain the finance/credit-risk domain and intended academic stakeholders: analyst, reviewer, model developer and evaluator. State that no lending action is automated.]

## 6. Dataset Source and Description
**Dataset:** Default of Credit Card Clients.  
**Source:** UCI Machine Learning Repository, https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients  
**Geography/vintage:** Taiwan, 2005.  
**Target:** `default.payment.next.month` (0/1).  
**Observed records/features:** 30,000 records and 25 source columns (ID, 23 predictor fields and the binary target). The model uses 23 predictor fields after excluding ID and the target.

## 7. Feature Description
[Describe credit limit, demographic-coded attributes, six repayment-status fields, six bill amounts, six payment amounts and engineered aggregate features. Clarify that ID is excluded.]

## 8. Data Quality Analysis
The supplied CSV contains 30,000 rows before cleaning and 30,000 after cleaning. The cleaning pass found 0 exact duplicate rows, 0 invalid or missing target rows, and 0 missing values across the supplied source columns. Target counts are 23,364 non-default records (class 0) and 6,636 default records (class 1), for an observed default prevalence of 22.12%. These figures are recorded in `artifacts/data_quality.json`; confirm them by rerunning the notebook. The fitted preprocessing pipeline retains imputers for robustness and fits them only on training folds.

## 9. Exploratory Data Analysis
[Insert target distribution, feature distributions, correlation heatmap, target relationships, repayment profile and IQR outlier plots. Interpret each chart.]

## 10. Preprocessing
[Describe stratified 60/20/20 train/validation/test split, fixed random state, numerical median imputation/scaling, categorical most-frequent imputation/one-hot encoding, and training-only fitting.]

## 11. Feature Engineering
[Explain six-month average bill, average/total payment, delayed-month count and maximum repayment-delay code.]

## 12. Feature Selection
[Explain identifier exclusion and training-fold `SelectKBest(f_classif)` selection. Include the selected transformed features from `artifacts/model_metadata.json` and explain why selection is not causal.]

## 13. Machine Learning Models
[Describe Dummy baseline, Logistic Regression, Decision Tree, Random Forest, SVM, KNN, AdaBoost and Gradient Boosting. Include strengths/limitations.]

## 14. Model Comparison
[Insert validation comparison table. Explain why no single metric is sufficient.]

## 15. Cross-Validation
[Insert stratified 5-fold CV results, mean and standard deviation where available. Discuss stability/generalisation.]

## 16. Hyperparameter Tuning
[Describe RandomizedSearchCV search space, folds, scoring and best parameters from your executed notebook.]

## 17. Ensemble Learning
[Compare Random Forest, Extra Trees, AdaBoost, Gradient Boosting, Soft Voting and Stacking. Identify at least four ensemble approaches and distinguish bagging/boosting/voting/stacking.]

## 18. Model Diversity
[Insert pairwise error-correlation and disagreement matrices. Explain whether members make complementary errors.]

## 19. Explainability and Feature Importance
[Insert permutation importance results. Explain the leading features in plain language and explicitly state importance is not causation. Describe the API sensitivity probe separately; it is not SHAP.]

## 20. Error Analysis
[Insert final test confusion matrix, false-positive/false-negative counts, examples/patterns and subgroup diagnostic table. Discuss limitations and potential consequences.]

## 21. Final Model Selection
[Name the model selected by mean training-fold CV PR-AUC. Use `artifacts/candidate_review.json` to discuss validation gap, generalisation, complexity and interpretability. Do not select using test metrics.]

## 22. ML Pipeline and Model Persistence
[Describe the complete fitted preprocessing + feature selection + estimator pipeline. State artifact path `models/model_pipeline.joblib`, version and reload verification.]

## 23. Backend API Architecture
[Describe FastAPI startup loading, Pydantic validation, `/health`, `/predict`, `/predict/batch`, analytics, diagnostics, governance and SQLite audit endpoints.]

## 24. Frontend UI
[Describe the warm ivory/forest/sage/terracotta visual system, responsive dashboard, charts, customer assessment, batch studio, model lab, review queue, governance, interactive 3D product walkthrough and original 3D MP4 motion study.]

## 25. Frontend–Backend–ML Integration
[Document one actual end-to-end prediction with a synthetic example. Include request/response screenshot and successful API health check. Remove personal data.]

## 26. Deployment
[Document local setup and, if performed, Docker/cloud deployment URLs. If not deployed, state honestly that deployment is pending and include the reproducible local run steps.]

## 27. Results and Interpretation
[Insert actual untouched test accuracy, balanced accuracy, precision, recall, F1, ROC-AUC, PR-AUC, MCC and Brier score. Interpret trade-offs and class imbalance.]

## 28. Limitations
- Historical Taiwan (2005) data; not representative of present-day Indian borrowers.
- No external validation or production probability-calibration certification.
- Potential demographic and historical bias; subgroup metrics are exploratory only.
- No live bureau, KYC, bank or regulatory integration.
- Sensitivity probes and permutation importance are not causal explanations.
- No production authentication, authorisation, privacy/security review or drift monitoring.

## 29. Future Improvements
[Discuss recent representative data, external validation, SHAP/LIME if suitable, probability calibration, fairness audit, drift monitoring, security, authentication, role-based access, explainability review and cloud deployment.]

## 30. Conclusion
[Summarise the work completed, measured evidence, application demonstration and human-review safeguards.]

## 31. References
1. UCI Machine Learning Repository. Default of Credit Card Clients. https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients
2. Scikit-learn documentation. https://scikit-learn.org/stable/
3. FastAPI documentation. https://fastapi.tiangolo.com/
4. React documentation. https://react.dev/
5. Recharts documentation. https://recharts.org/
