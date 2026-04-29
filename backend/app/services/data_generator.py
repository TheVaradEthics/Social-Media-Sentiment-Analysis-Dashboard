import random
import pandas as pd
from app.core.config import DATA_DIR, DATASET_PATH

POSITIVE_TEMPLATES = [
    "I love this product, it is amazing and useful",
    "Great service and fast delivery",
    "The app is smooth and very helpful",
    "Excellent quality and wonderful support",
    "I am happy with the experience",
    "This update is awesome and easy to use",
    "Customer support solved my issue quickly",
    "Highly recommended, great value for money",
    "The product exceeded my expectations",
    "Very satisfied with this service"
]

NEGATIVE_TEMPLATES = [
    "Worst experience ever, very disappointed",
    "The app keeps crashing and support is poor",
    "Bad quality and late delivery",
    "I hate this service, it is frustrating",
    "Terrible customer support",
    "The product stopped working after one day",
    "Very slow response and useless features",
    "Not worth the money",
    "I am unhappy with this purchase",
    "The latest update ruined the app"
]

NEUTRAL_TEMPLATES = [
    "The product arrived today",
    "The app has some new features",
    "Delivery was okay and packaging was normal",
    "I used the service yesterday",
    "The website layout has changed",
    "The price is listed on the product page",
    "I received a notification about the update",
    "The order status is showing shipped",
    "The feature is available in the menu",
    "I checked the dashboard this morning"
]


def create_synthetic_dataset(rows_per_class: int = 120) -> pd.DataFrame:
    data = []

    for _ in range(rows_per_class):
        data.append({"text": random.choice(POSITIVE_TEMPLATES), "sentiment": "positive"})
        data.append({"text": random.choice(NEGATIVE_TEMPLATES), "sentiment": "negative"})
        data.append({"text": random.choice(NEUTRAL_TEMPLATES), "sentiment": "neutral"})

    random.shuffle(data)
    return pd.DataFrame(data)


def save_synthetic_dataset(rows_per_class: int = 120) -> str:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    df = create_synthetic_dataset(rows_per_class)
    df.to_csv(DATASET_PATH, index=False)
    return str(DATASET_PATH)
