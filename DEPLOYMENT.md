# Deployment and Reproducibility

## Local development

Follow README.md. Train the model first so `models/model_pipeline.joblib` and `artifacts/` are populated.

## Docker Compose

Requirements: Docker Desktop with Compose. Run from the project root after notebook training:

```powershell
docker compose build
docker compose up
```

- Frontend: http://localhost:8080
- API: http://localhost:8000
- API docs: http://localhost:8000/docs

The frontend is built with `VITE_API_URL=http://localhost:8000`. The API reads the trained model and generated artifacts from the mounted `models/` and `artifacts/` directories. If the model is missing, the API starts in an unavailable state and reports the reason in `/health`; predictions return a clear 503.

## Cloud deployment (optional)

Cloud deployment is not performed by this source package. Before deploying, create separate frontend and backend services, configure `VITE_API_URL` to the public backend URL, configure `CREDGUARD_ALLOWED_ORIGINS` to the exact frontend origin, and securely include the trained model artifact and required artifacts in the backend deployment. Never commit real customer records, credentials or private data. Verify `/health`, `/docs` and one synthetic end-to-end prediction after deployment. Record actual URLs and deployment date in the report.

## Production caveat

The project is an academic prototype. Do not expose it publicly with real personal/financial data. Authentication, authorisation, rate limiting, secrets management, secure logging, privacy review, model governance, fairness validation, drift monitoring and regulatory review are required before any production use.
