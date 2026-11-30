# CredGuard AI
### Explainable Machine Learning-Based Credit Default Risk Prediction & Review System

<p align="center">
  <strong>An end-to-end machine learning application for credit-risk analysis, batch prediction, customer profiling, and human-in-the-loop review.</strong>
</p>

<p align="center">
  <a href="https://credguard-ai-sigma.vercel.app/">Live Application</a> ·
  <a href="https://credguard-ai-backend.onrender.com/docs">API Documentation</a> ·
  <a href="https://github.com/Lakshith-P/CredguardAI">Source Code</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Frontend-React%20%2B%20Vite-61DAFB?logo=react&logoColor=black" />
  <img src="https://img.shields.io/badge/Backend-FastAPI-009688?logo=fastapi&logoColor=white" />
  <img src="https://img.shields.io/badge/Machine%20Learning-Scikit--learn-F7931E?logo=scikitlearn&logoColor=white" />
  <img src="https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white" />
  <img src="https://img.shields.io/badge/Deployment-Vercel%20%7C%20Render-000000?logo=vercel" />
</p>

---

## 1. Project Overview

**CredGuard AI** is an end-to-end, explainable machine learning application designed to demonstrate how historical credit-card repayment information can be used to estimate credit default risk.

The platform combines a trained machine learning pipeline, FastAPI backend, and interactive React dashboard into a unified credit-risk intelligence workspace.

It supports individual customer assessments, batch CSV predictions, customer-level profiles, model evaluation, portfolio analytics, and human review workflows.

### Live Application

| Component | Link |
|---|---|
| Web Application | https://credguard-ai-sigma.vercel.app/ |
| Backend API | https://credguard-ai-backend.onrender.com/ |
| Swagger API Documentation | https://credguard-ai-backend.onrender.com/docs |
| GitHub Repository | https://github.com/Lakshith-P/CredguardAI |

---

## 2. Application Preview

> Add your actual application screenshots to `docs/images/` using the filenames listed below.

### Landing Page

![CredGuard AI Landing Page](docs/images/01-landing-page.png)

### Overview Dashboard

![CredGuard AI Overview Dashboard](docs/images/02-overview-dashboard.png)

### Portfolio Analytics

![Portfolio Analytics](docs/images/03-portfolio-analytics.png)

### Batch Studio

Upload a CSV containing multiple customer records and generate predictions for the complete batch.

![Batch Studio](docs/images/04-batch-studio.png)

### Batch Analytics

Explore customer risk distribution, probability trends, repayment patterns, and other visual summaries.

![Batch Analytics](docs/images/05-batch-analytics.png)

### Customer Profile

Inspect individual assessment details, financial attributes, repayment history, risk probability, and review notes.

![Customer Profile](docs/images/06-customer-profile.png)

### Model Lab

![Model Lab](docs/images/07-model-lab.png)

### Review Queue

![Review Queue](docs/images/08-review-queue.png)

### Governance

![Governance](docs/images/09-governance.png)

---

## 3. Key Features

| Module | Description |
|---|---|
| Overview Dashboard | Portfolio KPIs, default distribution, age cohorts, and repayment analytics |
| Portfolio Analytics | Credit-limit segmentation, repayment patterns, and customer cohort analysis |
| Data Quality | Dataset quality indicators and preprocessing evidence |
| Assess Customer | Individual assessment using 23 validated input features |
| Batch Studio | CSV upload and batch prediction for up to 500 records |
| Batch Analytics | Risk distribution, interactive charts, and customer-level summaries |
| Customer Profiles | Saved assessment details, six-period bill/payment history, risk probability, and review notes |
| Model Lab | Model comparison, validation metrics, ROC/PR analysis, confusion matrix, and feature importance |
| Review Queue | Assessment history, review status management, and audit export |
| Governance | Dataset lineage, limitations, intended use, and responsible-use safeguards |

### Machine Learning Capabilities

- Data preprocessing and feature engineering.
- Multiple classification algorithms.
- Random Forest and boosting models.
- Cross-validation and hyperparameter tuning.
- Voting and stacking ensembles.
- Model evaluation and comparison.
- Permutation feature importance.
- Error analysis and subgroup diagnostics.
- Complete preprocessing and prediction pipeline persistence.

---

## 4. System Architecture

![CredGuard AI Architecture](architecture.png)

### Architecture Workflow

```text
                  HISTORICAL CREDIT DATASET
                            |
                            v
                 DATA EXPLORATION & CLEANING
                            |
                            v
                  FEATURE ENGINEERING
                            |
                            v
                MODEL TRAINING & EVALUATION
                            |
                            v
                TRAINED MODEL PIPELINE
                  model_pipeline.joblib
                            |
                            v
                    FASTAPI BACKEND
                /       |          \
               /        |           \
          Prediction  Analytics   Assessment
               \        |           /
                \       |          /
                            |
                            v
                  REACT + VITE FRONTEND
                            |
             +--------------+--------------+
             |              |              |
             v              v              v
          Dashboard     Batch Studio   Customer Profile
             |              |              |
             +--------------+--------------+
                            |
                            v
                    REVIEW WORKFLOW
```

The trained model is loaded when the backend starts. Predictions use the saved pipeline rather than retraining the model for every request.

---

## 5. Technology Stack

### Frontend
- React
- TypeScript
- Vite
- Tailwind CSS
- Recharts
- Three.js / React Three Fiber
- Lucide Icons

### Backend
- Python
- FastAPI
- Pydantic
- Pandas
- NumPy
- SQLite

### Machine Learning
- Scikit-learn
- Random Forest
- Logistic Regression
- Decision Trees
- Support Vector Machines
- K-Nearest Neighbors
- AdaBoost
- Gradient Boosting
- Voting and Stacking Ensembles
- Joblib

### Deployment
- GitHub – Source control
- Vercel – Frontend hosting
- Render – Backend hosting

---

## 6. Dataset Information

This project uses the **UCI Default of Credit Card Clients** dataset.

| Property | Description |
|---|---|
| Dataset | Default of Credit Card Clients |
| Source | UCI Machine Learning Repository |
| Historical geography | Taiwan |
| Historical period | 2005 |
| Records | 30,000 |
| Input features | 23 |
| Target | Default payment next month |

The dataset includes:

- Credit limit
- Demographic codes
- Age
- Monthly repayment status
- Monthly bill statements
- Monthly payment amounts

The model uses the 23 input features and engineered repayment indicators.

---

## 7. Model Development Workflow

The Jupyter notebook implements the complete machine learning workflow:

1. Dataset loading and understanding.
2. Exploratory data analysis.
3. Data quality assessment.
4. Missing-value and duplicate handling.
5. Feature engineering.
6. Feature selection.
7. Train, validation, and test partitioning.
8. Baseline model development.
9. Classification algorithm comparison.
10. Cross-validation.
11. Hyperparameter optimization.
12. Ensemble model development.
13. Model diversity analysis.
14. Model evaluation.
15. ROC and Precision-Recall analysis.
16. Confusion matrix analysis.
17. Error analysis.
18. Feature importance.
19. Model persistence.
20. Pipeline reload verification.

### Evaluation Metrics

The project evaluates models using:

- Accuracy
- Precision
- Recall
- F1-score
- ROC-AUC
- PR-AUC
- Confusion Matrix

Actual evaluation values are generated by the notebook and stored in the `artifacts/` directory.

No benchmark score is hardcoded in this README.

---

## 8. Project Structure

```text
CredGuard-AI/
│
├── backend/
│   ├── app.py
│   └── tests/
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── App.tsx
│   │   └── styles.css
│   ├── package.json
│   └── vite.config.ts
│
├── dataset/
│   └── default_of_credit_card_clients.csv
│
├── models/
│   └── model_pipeline.joblib
│
├── artifacts/
│   ├── model_metadata.json
│   ├── test_metrics.json
│   ├── feature_importance.json
│   ├── model_diagnostics.json
│   ├── data_quality.json
│   └── validation_comparison.json
│
├── notebooks/
│   └── final_ml_project.ipynb
│
├── templates/
│   └── batch_upload_template.csv
│
├── reports/
│
├── docs/
│   └── images/
│
├── architecture.png
├── requirements.txt
├── README.md
└── .gitignore
```

Some generated artifacts and optional project files may differ depending on the executed notebook outputs.

---

## 9. Run Locally

### Prerequisites

- Python 3.12
- Node.js and npm
- Git
- VS Code (recommended)

### Step 1: Clone the repository

```bash
git clone https://github.com/Lakshith-P/CredguardAI.git
cd CredGuard-AI
```

### Step 2: Create Python environment

Windows PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks environment activation:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Install backend dependencies:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Step 3: Start the backend

From the project root:

```powershell
python -m uvicorn backend.app:app --reload --host 127.0.0.1 --port 8000
```

Backend:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### Step 4: Start the frontend

Open a second terminal:

```powershell
cd frontend
npm install
```

Create `frontend/.env`:

```env
VITE_API_URL=http://127.0.0.1:8000
```

Start the frontend:

```powershell
npm run dev
```

Frontend:

```text
http://localhost:5173
```

---

## 10. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Model and dataset readiness |
| GET | `/metadata` | Model metadata |
| GET | `/analytics` | Portfolio analytics |
| GET | `/analytics/quality` | Data quality |
| GET | `/model/performance` | Evaluation metrics |
| GET | `/model/comparison` | Model comparisons |
| GET | `/model/diagnostics` | Model diagnostics |
| GET | `/model/importance` | Feature importance |
| POST | `/predict` | Individual prediction |
| POST | `/predict/batch` | Batch predictions |
| POST | `/explain` | Sensitivity-based explanation |
| GET | `/assessments` | Saved assessment records |
| GET | `/assessments/{id}` | Customer assessment details |
| PATCH | `/assessments/{id}/notes` | Save reviewer notes |
| PATCH | `/assessments/{id}/review` | Update review status |
| GET | `/assessments/export` | Export assessment history |
| GET | `/governance` | Responsible-use information |

---

## 11. Deployment

### Frontend – Vercel

The React frontend is deployed on Vercel.

Configure:

| Setting | Value |
|---|---|
| Framework | Vite |
| Root Directory | `frontend` |
| Install Command | `npm ci` |
| Build Command | `npm run build` |
| Output Directory | `dist` |

Environment variable:

```env
VITE_API_URL=https://credguard-ai-backend.onrender.com
```

### Backend – Render

The FastAPI backend is deployed on Render.

Start command:

```bash
uvicorn backend.app:app --host 0.0.0.0 --port $PORT
```

The backend must have access to:

- `models/model_pipeline.joblib`
- `dataset/default_of_credit_card_clients.csv`
- Required files in `artifacts/`

Configure CORS to allow the deployed Vercel frontend domain.

### Deployment Health Check

```text
https://credguard-ai-backend.onrender.com/health
```

Expected healthy response includes:

```json
{
  "status": "ok",
  "model_loaded": true,
  "dataset_loaded": true,
  "dataset_rows": 30000,
  "model_load_error": null
}
```

---

## 12. Responsible Use and Limitations

**CredGuard AI is an academic and demonstration prototype. It is not a production credit-scoring or lending system.**

Important limitations:

- The dataset represents Taiwanese credit-card clients from 2005.
- It is not representative of current Indian borrowers.
- No live bank, credit bureau, KYC, or regulatory integration is provided.
- Model probability is an estimate, not certainty.
- Sensitivity probes are not causal explanations or SHAP values.
- Subgroup metrics are exploratory diagnostics, not a formal fairness certification.
- Human review is required.
- The application must not be used for automated credit approval, rejection, pricing, or real lending decisions.

Do not upload real personal or financial customer information to this academic demonstration.

---

## 13. Future Improvements

- Persistent managed database for deployed audit records.
- User authentication and role-based access control.
- Improved model monitoring and drift detection.
- Formal probability calibration.
- Fairness evaluation and independent validation.
- Automated deployment testing.
- Expanded explainability and model documentation.

---

## 14. Author and Repository

**Project:** CredGuard AI – Explainable ML-Based Credit Default Risk Prediction and Review System

**Repository:** [Lakshith-P/CredguardAI](https://github.com/Lakshith-P/CredguardAI)

**Live Application:** [CredGuard AI](https://credguard-ai-sigma.vercel.app/)

**Backend:** [FastAPI on Render](https://credguard-ai-backend.onrender.com/)

---

<p align="center">
  <strong>CredGuard AI</strong><br/>
  <em>Making Machine Learning Risk Insights More Transparent and Reviewable.</em>
</p>
