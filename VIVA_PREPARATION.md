# CredGuard AI — Viva Preparation

Use the notebook outputs from your own run when discussing results. Never memorise invented metrics.

## Core questions

**1. What problem does the project solve?**  
It studies whether a historical credit-card account will default in the next month. It is a binary classification prototype that demonstrates an end-to-end ML workflow, not a lending decision system.

**2. What is the target variable?**  
`default.payment.next.month`; 0 means no default and 1 means default.

**3. Which dataset is used?**  
UCI Default of Credit Card Clients, historical Taiwan 2005 data. It is included in `dataset/`. It is not representative of current Indian borrowers.

**4. Why is accuracy insufficient?**  
The target is imbalanced. A model can obtain high accuracy by predicting the majority class while missing defaults. Precision, recall, F1, ROC-AUC, PR-AUC and the confusion matrix provide complementary evidence.

**5. Why stratified splitting?**  
It preserves approximately the same target-class proportion in training, validation and test partitions.

**6. How do you prevent data leakage?**  
Imputation, scaling, one-hot encoding and feature selection are inside a scikit-learn Pipeline/ColumnTransformer and are fitted on training folds only. The test partition is excluded from tuning and selection.

**7. What feature engineering is performed?**  
Six-month average bill, average payment, total payment, count of delayed months and maximum repayment-delay code.

**8. Which models are compared?**  
Dummy baseline, Logistic Regression, Decision Tree, Random Forest, SVM, KNN, AdaBoost and Gradient Boosting; ensembles additionally include Extra Trees, Soft Voting and Stacking.

**9. Why Random Forest?**  
It is a required model and a bagging ensemble of decision trees. It can model nonlinear relationships and interactions, though it can be computationally heavier and less directly interpretable than a linear model.

**10. What is boosting?**  
Boosting trains learners sequentially so later learners focus on errors/residual patterns from earlier learners. This project compares AdaBoost and Gradient Boosting.

**11. What is voting?**  
A voting ensemble combines predictions from multiple base estimators. Soft voting averages predicted class probabilities.

**12. What is stacking?**  
Stacking trains a meta-estimator using base-estimator outputs, using internal cross-validation to generate training meta-features.

**13. What is model diversity?**  
Ensemble members should not all make identical errors. Error correlation and disagreement rates help assess whether their mistakes differ.

**14. What is PR-AUC?**  
Area under the precision–recall curve; it focuses on precision and recall for the positive class and is informative under class imbalance.

**15. What is permutation importance?**  
It measures how much a model score falls when one feature is shuffled. It measures model reliance, not causation.

**16. Is the `/explain` output SHAP?**  
No. It is a one-feature-at-a-time median-replacement sensitivity probe. It is not SHAP, not causal and not a validated individual explanation.

**17. Why save the complete pipeline?**  
The API must apply exactly the same imputation, scaling, encoding, feature selection and model transformation used during training. Saving the pipeline prevents preprocessing mismatch.

**18. What does the backend do?**  
FastAPI loads the saved joblib artifact at startup, validates input using Pydantic, calls the pipeline and returns prediction and probability as JSON. It does not retrain per request.

**19. How does the frontend connect?**  
React sends the 23 input fields to the `/predict` endpoint. The API returns a prediction, probability, risk band and audit ID; the UI displays the result.

**20. What is a false negative?**  
An actual default predicted as non-default. It is a missed default case. A false positive is a non-default predicted as default.

**21. Why is the test set untouched?**  
It estimates final generalisation after model selection. Using it for tuning or selection would bias the reported performance.

**22. What are the ethical limitations?**  
The dataset is historical and geographically specific, includes demographic attributes, may encode bias, and has no current Indian validation or formal fairness certification. Human review is required.

**23. What is required before production use?**  
Representative lawful data, external validation, calibration, fairness and privacy audits, security/access control, drift monitoring, model governance, regulatory review and human accountability.

## Demonstration sequence

1. Show `/health` and explain model/dataset readiness.
2. Open Overview and Portfolio; explain that values are computed from the dataset.
3. Open Data Quality and show the notebook-generated data-quality artifact.
4. Open the 3D Experience page; demonstrate the live WebGL scene and the original local MP4 motion study.
5. Open Model Lab; explain validation versus untouched test metrics, ROC/PR curves, confusion matrix and permutation importance.
6. Submit a synthetic customer profile; show the probability estimate and disclaimer.
7. Open Review Queue; update status and export audit CSV.
8. Open Batch Studio and score a small synthetic CSV.
9. Open Governance and explain the Taiwan 2005 limitation.

## Commands to remember

```powershell
# Project root
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
jupyter lab

# Backend terminal from project root
.\.venv\Scripts\Activate.ps1
cd backend
python -m uvicorn app:app --reload --port 8000

# Frontend terminal from project root
cd frontend
npm install
npm run dev

# Tests from project root
pytest backend/tests -q

# Production frontend build
cd frontend
npm run build
```
