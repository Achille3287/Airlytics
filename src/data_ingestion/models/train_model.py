import os
import json
from datetime import datetime

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import GridSearchCV, train_test_split

from ..evaluation.evaluate_model import evaluate_model


def train_model(
    data_path: str,
    model_output_path: str,
    metadata_path: str = "models/model_metadata.json",
    checkpoint_dir: str = "models/model_checkpoints",
    report_dir: str = "evaluation_reports",
):
    """Train a Random Forest model with hyperparameter search and evaluation.

    The function performs a grid search to find the best hyperparameters for a
    :class:`RandomForestRegressor`, evaluates the resulting model using MAE,
    MSE and R² and saves both the trained model and the evaluation results.

    Args:
        data_path: Path to the cleaned CSV used for training.
        model_output_path: Destination path for the trained model.
        metadata_path: Path where model metadata will be stored.
        checkpoint_dir: Directory for optional training checkpoints.
        report_dir: Directory where evaluation reports will be saved.

    Returns:
        RandomForestRegressor: The trained model.
    """

    if not os.path.exists(data_path):
        print(f"Errore: File di dati non trovato al percorso {data_path}")
        return None

    # Caricamento dei dati
    print(f"> Caricamento dei dati da {data_path}...")
    data = pd.read_csv(data_path)
    if data.empty:
        print("> Il file di dati è vuoto.")
        return None

    features = [
        "PM10",
        "CO",
        "SO2",
        "NO2",
        "O3",
        "temperature",
        "humidity",
        "wind_speed",
    ]

    X = data[features]
    y = data["PM2.5"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    param_grid = {
        "n_estimators": [50, 100, 200],
        "max_depth": [None, 10, 20],
    }

    print("> Ricerca dei migliori iperparametri con GridSearchCV...")
    search = GridSearchCV(
        RandomForestRegressor(random_state=42),
        param_grid,
        cv=3,
        scoring="neg_mean_squared_error",
        n_jobs=-1,
    )
    search.fit(X_train, y_train)

    best_model = search.best_estimator_
    print(f"> Migliori parametri trovati: {search.best_params_}")

    # Addestramento finale sul training set completo
    best_model.fit(X_train, y_train)

    # Valutazione del modello sui dati di test
    predictions = best_model.predict(X_test)
    metrics = evaluate_model(y_test, predictions, output_dir=report_dir)

    # Salvataggio del modello
    os.makedirs(os.path.dirname(model_output_path), exist_ok=True)
    joblib.dump(best_model, model_output_path)
    print(f"> Modello salvato in {model_output_path}")

    # Salvataggio dei metadati del modello
    metadata = {
        "model_name": "RandomForestRegressor",
        "training_date": datetime.now().strftime("%Y-%m-%d"),
        "hyperparameters": search.best_params_,
        "metrics": metrics,
    }
    os.makedirs(os.path.dirname(metadata_path), exist_ok=True)
    with open(metadata_path, "w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=4)
    print(f"> Metadati del modello salvati in {metadata_path}")

    # Salvataggio di un checkpoint opzionale
    checkpoint_path = os.path.join(checkpoint_dir, "checkpoint_finale.pkl")
    os.makedirs(os.path.dirname(checkpoint_path), exist_ok=True)
    joblib.dump(best_model, checkpoint_path)
    print(f"> Checkpoint salvato: {checkpoint_path}")

    return best_model

