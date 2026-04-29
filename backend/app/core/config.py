from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

DATA_DIR = BASE_DIR / "data"
MODELS_DIR = BASE_DIR / "models"
OUTPUTS_DIR = BASE_DIR / "outputs"

DATASET_PATH = DATA_DIR / "social_media_comments.csv"
MODEL_PATH = MODELS_DIR / "sentiment_model.pkl"
VECTORIZER_PATH = MODELS_DIR / "tfidf_vectorizer.pkl"
METRICS_PATH = OUTPUTS_DIR / "metrics.json"
PREDICTIONS_PATH = OUTPUTS_DIR / "latest_predictions.csv"

APP_NAME = "Social Media Sentiment Analysis Backend"
APP_VERSION = "1.0.0"
