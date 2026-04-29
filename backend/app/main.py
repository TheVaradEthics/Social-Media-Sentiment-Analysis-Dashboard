import pandas as pd
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import APP_NAME, APP_VERSION, PREDICTIONS_PATH
from app.schemas.sentiment import TextRequest, BatchTextRequest
from app.services.data_generator import save_synthetic_dataset
from app.services.model_service import (
    train_model,
    predict_sentiment,
    predict_batch,
    get_metrics,
    save_predictions_to_csv
)

app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description="Machine Learning backend API for Social Media Sentiment Analysis Dashboard"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {
        "message": APP_NAME,
        "version": APP_VERSION,
        "docs": "/docs",
        "health": "/health"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy", "api": "running"}


@app.post("/generate-dataset")
def generate_dataset(rows_per_class: int = 120):
    path = save_synthetic_dataset(rows_per_class=rows_per_class)
    return {
        "message": "Synthetic dataset generated successfully",
        "dataset_path": path,
        "rows": rows_per_class * 3
    }


@app.post("/train")
def train():
    try:
        metrics = train_model()
        return {
            "message": "Model trained successfully",
            "metrics": metrics
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/metrics")
def metrics():
    try:
        return get_metrics()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/predict")
def predict(request: TextRequest):
    try:
        return predict_sentiment(request.text)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/predict-batch")
def batch_predict(request: BatchTextRequest):
    try:
        return predict_batch(request.comments)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/predict-csv")
async def predict_csv(file: UploadFile = File(...)):
    try:
        if not file.filename.endswith(".csv"):
            raise HTTPException(status_code=400, detail="Please upload a CSV file.")

        df = pd.read_csv(file.file)

        if "text" not in df.columns:
            raise HTTPException(status_code=400, detail="CSV must contain a 'text' column.")

        comments = df["text"].dropna().astype(str).tolist()
        result = predict_batch(comments)

        save_predictions_to_csv(result["predictions"], PREDICTIONS_PATH)

        return {
            "message": "CSV analyzed successfully",
            "total": result["total"],
            "summary": result["summary"],
            "predictions_preview": result["predictions"][:10],
            "saved_output": str(PREDICTIONS_PATH)
        }

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
