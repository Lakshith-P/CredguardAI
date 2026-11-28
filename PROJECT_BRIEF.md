# CredGuard AI — Major Project Brief

## Product vision
An explainable, local-first credit-risk research and review workspace that demonstrates the full ML lifecycle from historical data to human-reviewed model outputs.

## Intended academic users
- Student developer: trains, evaluates and documents ML models.
- Risk analyst persona: explores historical portfolio patterns and tests a customer profile.
- Model reviewer persona: inspects test metrics, global feature reliance, sensitivity probes and limitations.
- Faculty/evaluator: follows the reproducible notebook, backend API and integrated web workflow.

## Distinctive project capabilities
1. Data-backed portfolio observatory rather than static dashboard cards.
2. Individual assessment with all 23 input attributes and a probability output.
3. Batch scoring workflow with CSV template and export.
4. Explainability panel that labels its method accurately as a sensitivity probe.
5. Local SQLite audit trail and human review status.
6. Model lab connected to measured notebook artifacts.
7. Governance page that makes data vintage, limitations and intended use visible.
8. Notebook-generated data-quality panel with missingness and cleaning evidence.
9. Model comparison studio with validation metrics, cross-validation, ensemble results, tuning evidence, ROC/PR curves, confusion matrix, calibration diagnostic and exploratory subgroup review.
10. Exportable assessment audit log and Docker Compose deployment path.
11. Interactive 3D WebGL product walkthrough, original local MP4 motion study and links into live product workflows.

## AI and privacy approach
The predictive AI is the trained scikit-learn pipeline. The app does not require paid LLM APIs, cloud model routing or transmission of customer profiles to third-party AI services. Model training and inference are local.

## Non-negotiable limitations
The historical dataset is from Taiwan in 2005. No claim is made that it is suitable for Indian lending. The app is an educational demonstration and must not make or automate lending decisions.
