"""Esegue l'intera pipeline di addestramento del modello.

La pipeline comprende:
1. Ingestione dei dati
2. Preprocessamento
3. Addestramento del modello con ricerca di iperparametri
4. Valutazione e salvataggio dei risultati
"""

from ..ingest_data import run_data_ingestion
from ..preprocessing.clean_data import clean_data
from .train_model import train_model


def run_training_pipeline():
    """Esegue sequenzialmente le fasi della pipeline di training."""

    raw_path = "dataset/raw/weather_ingested.csv"
    processed_path = "dataset/processed/weather_cleaned.csv"
    model_path = "models/random_forest_model.pkl"

    # 1. Data ingestion
    run_data_ingestion()

    # 2. Preprocessing
    clean_data(raw_path, output_path=processed_path)

    # 3. Training + evaluation (la funzione salva anche report e metadati)
    train_model(processed_path, model_path)


if __name__ == "__main__":
    run_training_pipeline()

