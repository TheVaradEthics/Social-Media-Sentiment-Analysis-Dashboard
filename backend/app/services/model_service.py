import json
from pathlib import Path
from typing import List, Dict, Any

import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split

from app.core.config import (
    DATASET_PATH,
    MODEL_PATH,
    VECTORIZER_PATH,
    METRICS_PATH,
    OUTPUTS_DIR,
    MODELS_DIR,
)
from app.services.preprocessing import preprocess_text
from app.services.data_generator import save_synthetic_dataset


def ensure_dataset_exists() -> None:
    if not DATASET_PATH.exists():
        save_synthetic_dataset(rows_per_class=120)


def train_model() -> Dict[str, Any]:
    ensure_dataset_exists()

    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(DATASET_PATH)

    required_columns = {"text", "sentiment"}
    if not required_columns.issubset(df.columns):
        raise ValueError("Dataset must contain 'text' and 'sentiment' columns.")

    df = df.dropna(subset=["text", "sentiment"])
    df["cleaned_text"] = df["text"].apply(preprocess_text)

    X = df["cleaned_text"]
    y = df["sentiment"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    vectorizer = TfidfVectorizer(max_features=5000, ngram_range=(1, 2))

    X_train_vec = vectorizer.fit_transform(X_train)
    X_test_vec = vectorizer.transform(X_test)

    model = LogisticRegression(max_iter=1000, class_weight="balanced")
    model.fit(X_train_vec, y_train)

    y_pred = model.predict(X_test_vec)

    accuracy = accuracy_score(y_test, y_pred)
    report = classification_report(y_test, y_pred, output_dict=True)
    labels = sorted(y.unique().tolist())
    cm = confusion_matrix(y_test, y_pred, labels=labels).tolist()

    joblib.dump(model, MODEL_PATH)
    joblib.dump(vectorizer, VECTORIZER_PATH)

    metrics = {
        "accuracy": round(float(accuracy), 4),
        "labels": labels,
        "classification_report": report,
        "confusion_matrix": cm,
        "training_rows": int(len(X_train)),
        "testing_rows": int(len(X_test)),
        "dataset_path": str(DATASET_PATH)
    }

    with open(METRICS_PATH, "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=4)

    return metrics


def load_model():
    if not MODEL_PATH.exists() or not VECTORIZER_PATH.exists():
        train_model()

    model = joblib.load(MODEL_PATH)
    vectorizer = joblib.load(VECTORIZER_PATH)
    return model, vectorizer


def predict_sentiment(text: str) -> Dict[str, Any]:
    model, vectorizer = load_model()

    processed_text = preprocess_text(text)
    vector = vectorizer.transform([processed_text])
    prediction = model.predict(vector)[0]

    confidence = 0.0
    if hasattr(model, "predict_proba"):
        probability = model.predict_proba(vector)[0]
        confidence = float(max(probability))

    return {
        "text": text,
        "sentiment": prediction,
        "confidence": round(confidence, 4)
    }


def predict_batch(comments: List[str]) -> Dict[str, Any]:
    predictions = [predict_sentiment(comment) for comment in comments]

    summary = {}
    for item in predictions:
        sentiment = item["sentiment"]
        summary[sentiment] = summary.get(sentiment, 0) + 1

    return {
        "total": len(predictions),
        "predictions": predictions,
        "summary": summary
    }


def get_metrics() -> Dict[str, Any]:
    if not METRICS_PATH.exists():
        return train_model()

    with open(METRICS_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def save_predictions_to_csv(predictions: List[Dict[str, Any]], path: Path) -> str:
    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(predictions).to_csv(path, index=False)
    return str(path)
