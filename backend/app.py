from __future__ import annotations
from pathlib import Path
from datetime import datetime, timezone
import json, sqlite3, math, os, io, csv
import joblib
import numpy as np
import pandas as pd
from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, ConfigDict

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "models" / "model_pipeline.joblib"
META_PATH = ROOT / "artifacts" / "model_metadata.json"
METRICS_PATH = ROOT / "artifacts" / "test_metrics.json"
DIAGNOSTICS_PATH = ROOT / "artifacts" / "model_diagnostics.json"
QUALITY_PATH = ROOT / "artifacts" / "data_quality.json"
EXPERIMENTS_PATH = ROOT / "artifacts" / "validation_comparison.json"
DATA_PATH = ROOT / "dataset" / "default_of_credit_card_clients.csv"
DB_PATH = ROOT / "artifacts" / "credguard_audit.sqlite3"
app = FastAPI(title="CredGuard AI — Risk Intelligence API", version="3.0.0",
              description="Local-first academic decision-support prototype. Not for lending decisions.")

allowed_origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "https://credguard-ai-sigma.vercel.app",
]

# Allow additional explicitly configured origins through Render environment variables.
extra_origins = os.getenv("CREDGUARD_ALLOWED_ORIGINS", "")
allowed_origins.extend(
    origin.strip().rstrip("/")
    for origin in extra_origins.split(",")
    if origin.strip()
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=list(set(allowed_origins)),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

model = None
metadata: dict = {}
metrics: dict = {}
model_diagnostics: dict = {}
data_quality: dict = {}
model_experiments: dict = {}
model_load_error: str | None = None
dataset: pd.DataFrame | None = None

FEATURES = ["LIMIT_BAL","SEX","EDUCATION","MARRIAGE","AGE","PAY_0","PAY_2","PAY_3","PAY_4","PAY_5","PAY_6",
            "BILL_AMT1","BILL_AMT2","BILL_AMT3","BILL_AMT4","BILL_AMT5","BILL_AMT6",
            "PAY_AMT1","PAY_AMT2","PAY_AMT3","PAY_AMT4","PAY_AMT5","PAY_AMT6"]
BILL = [f"BILL_AMT{i}" for i in range(1,7)]
PAY = [f"PAY_AMT{i}" for i in range(1,7)]
STATUS = ["PAY_0","PAY_2","PAY_3","PAY_4","PAY_5","PAY_6"]

class CustomerFeatures(BaseModel):
    model_config = ConfigDict(extra="forbid")
    LIMIT_BAL: float = Field(gt=0, le=100000000)
    SEX: int = Field(ge=1, le=2)
    EDUCATION: int = Field(ge=0, le=6)
    MARRIAGE: int = Field(ge=0, le=3)
    AGE: int = Field(ge=18, le=100)
    PAY_0: int = Field(ge=-2, le=9); PAY_2: int = Field(ge=-2, le=9)
    PAY_3: int = Field(ge=-2, le=9); PAY_4: int = Field(ge=-2, le=9)
    PAY_5: int = Field(ge=-2, le=9); PAY_6: int = Field(ge=-2, le=9)
    BILL_AMT1: float; BILL_AMT2: float; BILL_AMT3: float
    BILL_AMT4: float; BILL_AMT5: float; BILL_AMT6: float
    PAY_AMT1: float = Field(ge=0); PAY_AMT2: float = Field(ge=0); PAY_AMT3: float = Field(ge=0)
    PAY_AMT4: float = Field(ge=0); PAY_AMT5: float = Field(ge=0); PAY_AMT6: float = Field(ge=0)

def db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    con=sqlite3.connect(DB_PATH)
    con.execute("""CREATE TABLE IF NOT EXISTS assessments(
      id INTEGER PRIMARY KEY AUTOINCREMENT, created_at TEXT, probability REAL, prediction INTEGER,
      model_name TEXT, input_json TEXT, review_status TEXT DEFAULT 'Pending')""")
    try: con.execute("ALTER TABLE assessments ADD COLUMN review_notes TEXT DEFAULT ''")
    except sqlite3.OperationalError: pass
    con.commit()
    return con

def load_dataset():
    global dataset
    if DATA_PATH.exists():
        # The supplied UCI CSV has a metadata row followed by its actual header.
        try:
            d=pd.read_csv(DATA_PATH, header=1)
            d=d.rename(columns={"default payment next month":"DEFAULT"})
            if "DEFAULT" in d.columns:
                d=d.drop(columns=[c for c in ["ID"] if c in d.columns])
                for c in d.columns: d[c]=pd.to_numeric(d[c], errors="coerce")
                dataset=d.dropna(subset=["DEFAULT"])
        except Exception:
            dataset=None

def enrich(frame: pd.DataFrame) -> pd.DataFrame:
    x=frame.copy()
    x["AVG_BILL_AMT_6M"]=x[BILL].mean(axis=1)
    x["AVG_PAYMENT_AMT_6M"]=x[PAY].mean(axis=1)
    x["TOTAL_PAYMENT_AMT_6M"]=x[PAY].sum(axis=1)
    x["DELAY_MONTHS_COUNT"]=x[STATUS].gt(0).sum(axis=1)
    x["MAX_REPAYMENT_DELAY_CODE"]=x[STATUS].max(axis=1)
    return x

@app.on_event("startup")
def startup():
    global model, metadata, metrics, model_diagnostics, data_quality, model_experiments, model_load_error
    if MODEL_PATH.exists():
        try:
            model = joblib.load(MODEL_PATH)
            model_load_error = None
        except Exception as exc:
            model = None
            model_load_error = f"Could not load model artifact: {type(exc).__name__}: {exc}. Install the scikit-learn version used to train the artifact and retrain if necessary."
    if META_PATH.exists(): metadata=json.loads(META_PATH.read_text(encoding="utf-8"))
    if METRICS_PATH.exists(): metrics=json.loads(METRICS_PATH.read_text(encoding="utf-8"))
    if DIAGNOSTICS_PATH.exists(): model_diagnostics=json.loads(DIAGNOSTICS_PATH.read_text(encoding="utf-8"))
    if QUALITY_PATH.exists(): data_quality=json.loads(QUALITY_PATH.read_text(encoding="utf-8"))
    if EXPERIMENTS_PATH.exists():
        model_experiments["validation"] = json.loads(EXPERIMENTS_PATH.read_text(encoding="utf-8"))
    cv_path = ROOT / "artifacts" / "cross_validation_results.json"
    ensemble_path = ROOT / "artifacts" / "ensemble_comparison.json"
    tuning_path = ROOT / "artifacts" / "tuning_results.json"
    candidate_review_path = ROOT / "artifacts" / "candidate_review.json"
    if cv_path.exists(): model_experiments["cross_validation"] = json.loads(cv_path.read_text(encoding="utf-8"))
    if ensemble_path.exists(): model_experiments["ensembles"] = json.loads(ensemble_path.read_text(encoding="utf-8"))
    if tuning_path.exists(): model_experiments["tuning"] = json.loads(tuning_path.read_text(encoding="utf-8"))
    if candidate_review_path.exists(): model_experiments["candidate_review"] = json.loads(candidate_review_path.read_text(encoding="utf-8"))
    load_dataset()
    db().close()

@app.get("/")
def root(): return {"service":"CredGuard AI","version":"3.0.0","docs":"/docs"}
@app.get("/health")
def health():
    return {"status":"ok","model_loaded":model is not None,"dataset_loaded":dataset is not None,
            "dataset_rows":int(len(dataset)) if dataset is not None else 0,"service":"CredGuard AI","model_load_error":model_load_error}
@app.get("/metadata")
def get_metadata():
    return {"metadata":metadata,"metrics":metrics,"model_loaded":model is not None,"model_load_error":model_load_error}
@app.get("/analytics")
def analytics():
    if dataset is None: raise HTTPException(503,"Dataset not available. Check dataset/default_of_credit_card_clients.csv.")
    d=dataset
    total=len(d); defaults=int(d.DEFAULT.sum()); nondefaults=total-defaults
    age=d.assign(age_band=pd.cut(d.AGE,[0,25,35,45,55,120],labels=["≤25","26–35","36–45","46–55","56+"])).groupby("age_band",observed=False).DEFAULT.agg(["count","mean"]).reset_index()
    repayment=[]
    for col in STATUS:
        repayment.append({"period":col.replace("PAY_","M"),"on_time_or_early":int((d[col]<=0).sum()),"delayed":int((d[col]>0).sum())})
    limit_bins=pd.cut(d.LIMIT_BAL,bins=[0,50000,100000,200000,500000,1e9],labels=["≤50k","50–100k","100–200k","200–500k","500k+"])
    limit_profile=d.assign(limit_band=limit_bins).groupby("limit_band",observed=False).DEFAULT.agg(["count","mean"]).reset_index()
    return {"dataset":{"rows":total,"features":23,"defaults":defaults,"non_defaults":nondefaults,
        "default_rate":round(defaults/total,4),"source":"UCI Default of Credit Card Clients","period":"Taiwan · 2005"},
        "age_profile":[{"band":str(r.age_band),"count":int(r["count"]),"default_rate":round(float(r["mean"]),4)} for _,r in age.iterrows()],
        "repayment":[{**r,"delayed_rate":round(r["delayed"]/(r["delayed"]+r["on_time_or_early"]),4)} for r in repayment],
        "credit_limit_profile":[{"band":str(r.limit_band),"count":int(r["count"]),"default_rate":round(float(r["mean"]),4)} for _,r in limit_profile.iterrows()],
        "average_credit_limit":round(float(d.LIMIT_BAL.mean()),2),"median_age":round(float(d.AGE.median()),1)}
@app.get("/model/performance")
def model_performance():
    if not metrics: return {"available":False,"message":"Run the notebook through final untouched-test evaluation to generate artifacts/test_metrics.json."}
    return {"available":True,"selected_model":metadata.get("selected_model","Not recorded"),"metrics":metrics,
            "cv_pr_auc":metadata.get("cv_pr_auc"),"evaluation":"Untouched stratified test split"}
@app.get("/model/comparison")
def model_comparison():
    if not model_experiments:
        return {"available": False, "message": "Run the notebook model comparison, CV and ensemble sections to export experiment artifacts."}
    return {"available": True, **model_experiments}

@app.get("/model/diagnostics")
def model_diagnostics_endpoint():
    if not model_diagnostics:
        return {"available": False, "message": "Run the notebook final evaluation to create artifacts/model_diagnostics.json."}
    return {"available": True, **model_diagnostics}

@app.get("/analytics/quality")
def analytics_quality():
    if not data_quality:
        return {"available": False, "message": "Run the notebook data-cleaning section to create artifacts/data_quality.json."}
    return {"available": True, **data_quality}

@app.get("/model/importance")
def model_importance():
    p=ROOT/"artifacts"/"feature_importance.json"
    if not p.exists(): return {"available":False,"message":"Run the notebook to export permutation importance."}
    return {"available":True,"features":json.loads(p.read_text(encoding="utf-8"))}
def predict_frame(frame: pd.DataFrame):
    if model is None: raise HTTPException(503,"Trained model missing. Run notebooks/final_ml_project.ipynb first.")
    enriched=enrich(frame)
    pred=model.predict(enriched)
    proba=model.predict_proba(enriched)[:,1] if hasattr(model,"predict_proba") else np.full(len(frame),np.nan)
    return pred,proba
def save_assessment(p,prob,inp):
    with db() as con:
        cur=con.execute("INSERT INTO assessments(created_at,probability,prediction,model_name,input_json) VALUES(?,?,?,?,?)",
          (datetime.now(timezone.utc).isoformat(),float(prob),int(p),metadata.get("selected_model","trained pipeline"),json.dumps(inp)))
        return cur.lastrowid
@app.post("/predict")
def predict(payload: CustomerFeatures):
    frame=pd.DataFrame([payload.model_dump()])
    pred,proba=predict_frame(frame); probability=float(proba[0]); prediction=int(pred[0])
    assessment_id=save_assessment(prediction,probability,payload.model_dump())
    return {"assessment_id":assessment_id,"prediction":prediction,"result":"Elevated risk signal" if prediction else "Lower risk signal",
      "default_probability":probability,"model":metadata.get("selected_model","Trained pipeline"),
      "risk_band":"High" if probability>=.5 else "Watch" if probability>=.25 else "Lower",
      "disclaimer":"Historical model estimate only. Not a credit decision, guarantee or recommendation."}
@app.post("/predict/batch")
def predict_batch(payload: list[CustomerFeatures]):
    if not payload: raise HTTPException(400,"Provide at least one record.")
    if len(payload)>500: raise HTTPException(413,"Batch limit is 500 records.")
    frame=pd.DataFrame([p.model_dump() for p in payload]); pred,proba=predict_frame(frame)
    out=[]
    for i,(p,pr) in enumerate(zip(pred,proba)):
        inp=payload[i].model_dump()
        aid=save_assessment(int(p),float(pr),inp)
        item={"row":i+1,"assessment_id":aid,"prediction":int(p),"default_probability":float(pr),
              "risk_band":"High" if pr>=.5 else "Watch" if pr>=.25 else "Lower"}
        out.append(item)
    return {"count":len(out),"results":out,"disclaimer":"Historical academic model output; review each record. Not for lending decisions."}
@app.post("/explain")
def explain(payload: CustomerFeatures):
    if model is None: raise HTTPException(503,"Trained model missing.")
    row=pd.DataFrame([payload.model_dump()])
    base=enrich(row)
    base_prob=float(model.predict_proba(base)[0][1])
    # One-at-a-time median replacement is a sensitivity probe, not a causal or SHAP attribution.
    reference={}
    if dataset is not None:
        reference=dataset[FEATURES].median(numeric_only=True).to_dict()
    else:
        reference={k:float(row[k].iloc[0]) for k in FEATURES}
    effects=[]
    for f in FEATURES:
        altered=row.copy()
        altered.loc[:,f]=reference.get(f,altered[f].iloc[0])
        p=float(model.predict_proba(enrich(altered))[0][1])
        effects.append({"feature":f,"value":float(row[f].iloc[0]),"reference_value":float(reference.get(f,0)),
                        "probability_change":round(base_prob-p,6),"sensitivity":round(abs(base_prob-p),6)})
    effects.sort(key=lambda z:z["sensitivity"],reverse=True)
    return {"default_probability":base_prob,"probes":effects[:8],
      "method":"One-feature-at-a-time median replacement sensitivity probe",
      "caveat":"This is not SHAP, causal inference or a validated individual explanation. Correlated features and interactions are not isolated."}
@app.get("/assessments")
def assessments(limit:int=20):
    limit=max(1,min(limit,100))
    with db() as con:
        rows=con.execute("SELECT id,created_at,probability,prediction,model_name,review_status FROM assessments ORDER BY id DESC LIMIT ?",(limit,)).fetchall()
    return {"items":[{"id":r[0],"created_at":r[1],"default_probability":r[2],"prediction":r[3],"model":r[4],"review_status":r[5]} for r in rows]}
@app.get("/assessments/{assessment_id:int}")
def get_assessment(assessment_id:int):
    with db() as con:
        row=con.execute("SELECT id,created_at,probability,prediction,model_name,input_json,review_status,COALESCE(review_notes,'') FROM assessments WHERE id=?",(assessment_id,)).fetchone()
    if not row: raise HTTPException(404,"Customer assessment not found. Check the customer reference ID.")
    prob=float(row[2] or 0)
    return {"id":row[0],"created_at":row[1],"default_probability":prob,"prediction":row[3],"model_name":row[4],"features":json.loads(row[5] or "{}"),"review_status":row[6],"review_notes":row[7],"risk_band":"High" if prob>=.5 else "Watch" if prob>=.25 else "Lower"}

@app.patch("/assessments/{assessment_id:int}/notes")
def save_review_notes(assessment_id:int, notes:str=""):
    with db() as con:
        cur=con.execute("UPDATE assessments SET review_notes=? WHERE id=?",(notes[:4000],assessment_id))
        if cur.rowcount==0: raise HTTPException(404,"Assessment not found.")
    return {"id":assessment_id,"saved":True}

@app.get("/assessments/export")
def export_assessments():
    with db() as con:
        rows = con.execute("SELECT id,created_at,probability,prediction,model_name,review_status FROM assessments ORDER BY id DESC").fetchall()
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["id", "created_at", "default_probability", "prediction", "model_name", "review_status"])
    writer.writerows(rows)
    output.seek(0)
    return StreamingResponse(iter([output.getvalue()]), media_type="text/csv",
                             headers={"Content-Disposition": "attachment; filename=credguard_assessment_audit.csv"})

@app.patch("/assessments/{assessment_id:int}/review")
def review_assessment(assessment_id:int, status:str= "Reviewed"):
    if status not in ["Pending","Reviewed","Escalated","Closed"]: raise HTTPException(400,"Invalid review status.")
    with db() as con:
        cur=con.execute("UPDATE assessments SET review_status=? WHERE id=?",(status,assessment_id))
        if cur.rowcount==0: raise HTTPException(404,"Assessment not found.")
    return {"id":assessment_id,"review_status":status}
@app.get("/governance")
def governance():
    return {"data_vintage":"2005","geography":"Taiwan","target":"default.payment.next.month",
      "excluded_from_use":["automated approval or rejection","interest-rate or credit-limit setting","production lending decisions"],
      "controls":["Human review required","Prediction probability is not certainty","Historical data and potential bias disclosed",
      "Audit log is local to this machine","No external AI provider or customer data transfer"],
      "known_limitations":["Not representative of current Indian borrowers","No current regulatory or bureau integration",
      "No formal probability calibration or fairness certification","Median sensitivity probes are not causal explanations"]}
