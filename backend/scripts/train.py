from app.services.model_service import train_model

if __name__ == "__main__":
    metrics = train_model()
    print("Model trained successfully!")
    print(f"Accuracy: {metrics['accuracy']}")
    print(f"Labels: {metrics['labels']}")
