from app.services.data_generator import save_synthetic_dataset

if __name__ == "__main__":
    path = save_synthetic_dataset(rows_per_class=120)
    print(f"Synthetic dataset saved at: {path}")
