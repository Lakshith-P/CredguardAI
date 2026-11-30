# CredGuard AI — CA4 End-to-End ML Project

**Course:** CSE305 Machine Learning Fundamentals · CA4 · 30 marks  
**Project:** Explainable Machine Learning-Based Credit Default Risk Prediction and Review System

CredGuard AI demonstrates the complete ML lifecycle required by the CA4 brief: data collection and understanding, data quality, EDA, preprocessing, feature engineering and selection, baseline and multiple classifiers, cross-validation, hyperparameter tuning, ensembles, diversity, explainability, error analysis, final model persistence, FastAPI inference, React UI, integration, deployment preparation and real-world interpretation.

> **Academic prototype only.** The supplied UCI dataset represents Taiwanese credit-card clients in 2005. It is not representative of current Indian borrowers and must not be used for automated credit approval/rejection, pricing or production lending decisions.

## Product modules

| Module | Functionality |
|---|---|
| Overview | Data-backed KPI cards, target donut, age cohort chart, repayment trends, credit exposure and insights |
| Portfolio | Age/credit-limit cohort comparisons, repayment mix and portfolio summaries |
| Data quality | Notebook-generated row counts, duplicate/invalid target removal, missingness and cleaning decisions |
| 3D experience | Interactive WebGL product walkthrough, original 6-second MP4 motion study, scroll storytelling and routes into working product modules |
| Assess customer | Validated 23-feature input form, saved-pipeline probability, prototype risk band and sensitivity probes |
| Batch studio | CSV upload, up to 500 records, per-row probability and downloadable results |
| Model lab | Actual validation comparison, cross-validation, ensemble results, tuning evidence, test metrics, ROC/PR curves, confusion matrix, subgroup diagnostics and permutation importance |
| Review queue | SQLite audit history, review status updates and audit CSV export |
| Governance | Data lineage, intended-use restrictions, ethical limitations and production-readiness requirements |

All displayed metrics and charts are sourced from the included dataset or notebook-generated artifacts. The application does not invent model results. The 3D experience combines an interactive browser-rendered WebGL scene with an original locally hosted MP4 motion study.

## Architecture

See `architecture.png` and `CA4_TRACEABILITY_MATRIX.md`.

```text
UCI dataset → Jupyter notebook → fitted preprocessing + feature-selection + model pipeline
                                      ↓
                         models/model_pipeline.joblib
                                      ↓
              FastAPI (validation, prediction, analytics, diagnostics, audit)
                                      ↓
       React + Recharts + interactive Three.js/WebGL product workspace and local MP4 motion study
```

The backend loads the serialized pipeline once at startup and does not retrain per request. The notebook and API use the same engineered feature definitions.

## Requirements

- Windows 10/11 or Linux/macOS
- Python 3.12 recommended
- Node.js 20 LTS or newer
- VS Code / Jupyter
- Optional: Docker Desktop with Compose

Scikit-learn is pinned to **1.6.1** to avoid joblib model-persistence incompatibility. Install the dependencies from the project root.

## 1. Python environment

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## 2. Train and evaluate the ML workflow

```powershell
jupyter lab
```

Open `notebooks/final_ml_project.ipynb`, choose the `.venv` kernel and select **Run All**. The notebook has all 33 required CA4 sections and implements:

- stratified 60/20/20 train/validation/test partitioning with fixed random state;
- train-fold-only preprocessing and ANOVA F-score feature selection;
- DummyClassifier baseline;
- Logistic Regression, Decision Tree, Random Forest, linear SVM, KNN, AdaBoost and Gradient Boosting;
- 5-fold Stratified CV and RandomizedSearchCV;
- Random Forest, Extra Trees, AdaBoost, Gradient Boosting, Soft Voting and Stacking;
- model error correlation and disagreement analysis;
- permutation importance, validation/test false-positive and false-negative analysis;
- held-out test metrics, confusion matrix, ROC/PR, Brier/calibration diagnostic and exploratory subgroup metrics;
- complete pipeline export and reload verification.

The test set is not used for model selection or tuning. The final test evaluation is performed after model selection. Run all cells top-to-bottom and do not copy unexecuted example values into the report.

Expected outputs:

```text
models/model_pipeline.joblib
artifacts/model_metadata.json
artifacts/data_quality.json
artifacts/test_metrics.json
artifacts/feature_importance.json
artifacts/model_diagnostics.json
artifacts/subgroup_review.json
artifacts/validation_comparison.json
artifacts/cross_validation_results.json
artifacts/ensemble_comparison.json
artifacts/tuning_results.json
artifacts/candidate_review.json
```

## 3. Start the backend

Open a new terminal at the project root:

```powershell
.\.venv\Scripts\Activate.ps1
cd backend
python -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

Check:
- http://127.0.0.1:8000/health
- http://127.0.0.1:8000/docs
- http://127.0.0.1:8000/analytics

If `/health` reports `model_loaded: false`, inspect `model_load_error`, verify the scikit-learn version is 1.6.1, and confirm the notebook created `models/model_pipeline.joblib`. Restart the API after generating notebook artifacts.

## 4. Start the frontend

Open another terminal at the project root:

```powershell
cd frontend
npm install
npm run dev
```

Open http://localhost:5173. The frontend defaults to `http://127.0.0.1:8000`; set `VITE_API_URL` in `frontend/.env` if the API runs elsewhere.

## 5. API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Dataset/model readiness and model-load error |
| GET | `/metadata` | Model and dataset metadata |
| GET | `/analytics` | Portfolio/cohort/repayment analytics |
| GET | `/analytics/quality` | Notebook-generated data-quality evidence |
| GET | `/model/performance` | Untouched test-set metrics |
| GET | `/model/comparison` | Validation, CV, ensemble and tuning results |
| GET | `/model/diagnostics` | ROC/PR, confusion matrix, calibration and subgroup diagnostics |
| GET | `/model/importance` | Permutation feature importance |
| POST | `/predict` | Individual prediction and probability |
| POST | `/predict/batch` | Batch prediction, max 500 rows |
| POST | `/explain` | One-feature-at-a-time median-replacement sensitivity probes |
| GET | `/assessments` | Local SQLite audit queue |
| GET | `/assessments/export` | Download assessment audit CSV |
| PATCH | `/assessments/{id}/review?status=Reviewed` | Update human review status |
| GET | `/governance` | Data vintage, intended-use limits and safeguards |

## 6. Batch CSV

The file `templates/batch_upload_template.csv` contains the exact 23 input columns. Do not include names, phone numbers, account numbers or other personal identifiers. Batch scoring is capped at 500 rows per request.

## 7. Tests and production build

From the project root:

```powershell
pytest backend/tests -q
```

Frontend production build:

```powershell
cd frontend
npm run build
```

## 8. Docker Compose (optional)

Train the model first, then from project root:

```powershell
docker compose build
docker compose up
```

- Frontend: http://localhost:8080
- API: http://localhost:8000
- Swagger: http://localhost:8000/docs

See `DEPLOYMENT.md` for container and optional cloud deployment guidance.

## 9. CA4 deliverables

- Notebook: `notebooks/final_ml_project.ipynb`
- Model artifact: `models/model_pipeline.joblib` (generated after Run All)
- Backend: `backend/app.py`
- Frontend: `frontend/src/`
- Architecture: `architecture.png`
- Requirements map: `CA4_TRACEABILITY_MATRIX.md`
- Report templates: `reports/CA4_PROJECT_REPORT_TEMPLATE.md` and `.docx`
- Viva guide: `VIVA_PREPARATION.md`
- Setup/deployment: this README, `DEPLOYMENT.md`, `requirements.txt`

## 10. Honest completion status

Source code, notebook structure, API routes, React pages, traceability, documentation and API contract tests are included. Runtime-dependent deliverables still require your local execution: run all notebook cells, generate artifacts, verify model reload, start the API, run the frontend, complete `npm run build`, perform one end-to-end prediction, capture your own screenshots and fill the report with measured outputs. Cloud deployment is optional and is not claimed as already completed.

## Responsible use

This project is for coursework and demonstration only. No current Indian credit bureau, KYC, banking or regulatory source is integrated. There is no formal fairness certification, external validation, probability calibration certification, production authentication or drift monitoring. Subgroup metrics are exploratory diagnostics, not a fairness audit. Human review is mandatory; do not use outputs to make decisions affecting real people.

## Customer profile and review workflow (enhanced build)

- **Assess Customer:** Look up an existing customer using the assessment reference ID. The profile shows the saved input attributes, estimated default probability, six-period bill/payment history, repayment status codes and a sensitivity view. The 23-field manual form remains available as an optional fallback.
- **Batch Studio:** Each uploaded row is saved as an assessment record and receives a unique assessment ID. Results are grouped by High / Watch / Lower risk and can be opened as individual customer profiles.
- **Review Queue:** Filter the audit list by review status or customer ID, update review status, and open any record to inspect its profile.
- **Important data boundary:** Bill minus payment is shown as a simple historical difference, not a verified outstanding balance. No live bank, bureau, KYC or payment account is connected.

## Vercel + backend deployment

Vercel hosts the React frontend only. It does not automatically host this FastAPI service, the trained `.joblib` model, or the audit database. Deploy the backend separately (for example, as a Render Web Service), place the trained model and dataset where the backend can read them, and configure the backend's allowed CORS origins for the Vercel domain. In Vercel set `VITE_API_URL` to the deployed backend base URL, then redeploy the frontend. The current SQLite audit store is local-file persistence; for durable multi-instance production use, move audit storage to a managed database and add authentication and access control before using real customer information.

## Enhanced build verification

The enhanced backend was syntax-checked, its existing backend test suite passed (4 tests), the submission verifier passed (14/14 checks), and a direct API-function smoke test confirmed that batch rows are persisted and can be retrieved by their generated assessment IDs. The frontend production build was not run in this environment because dependency installation did not complete; run `npm install` followed by `npm run build` in `frontend/` before deployment.

## Customer workflow refinements in this build

- Customer profile now includes six-period bill totals, payment totals, delayed-period count, a bill-to-payment coverage indicator, bill/payment charts, repayment ledger, sensitivity probes, and saved reviewer notes.
- Batch output is ordered by risk severity (High, Watch, Lower) and then probability within each band. Risk tabs remain available, and every persisted assessment row opens its own profile.
- Overview chart cards expose drill-down tables for repayment outcomes, age cohorts, repayment periods and credit-limit segments.
- Review notes use the existing `/assessments/{id}/notes` API and are stored with the local audit record.
- Sidebar environment wording describes the configured runtime/API rather than claiming data is permanently local. When deployed, the frontend talks to the backend URL configured through `VITE_API_URL`.

## Verification for this revision

- Backend API contract tests: 4 passed.
- Static CA4 submission verifier: 14/14 passed; notebook code cells parse.
- Frontend production build: not verified here. `npm install` did not complete within the available execution window, so run `npm install` and `npm run build` from `frontend/` before deployment. Do not treat this package as a production-certified credit system.
