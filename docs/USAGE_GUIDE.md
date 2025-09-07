# Guida all'utilizzo

## Avvio del Sistema

Esegui il progetto con il comando:

python index.py

### Ingestione dati da ARPA Puglia

Per ottenere le ultime misurazioni degli inquinanti e salvarle in `dataset/raw/` esegui:

```bash
python -c "from src.data_ingestion.ingest_data import run_data_ingestion; run_data_ingestion()"
```

## Funzionalità Principali

1. **Ingestione dei dati:** Caricamento dei dati grezzi.
2. **Preprocessing:** Pulizia e normalizzazione dei dati.
3. **Addestramento:** Allenamento del modello di **Random Forest**.
4. **Previsione:** Calcolo delle previsioni sui dati aggiornati.
5. **Valutazione:** Generazione di metriche di performance.

## Percorso dei dati

- **Dati grezzi:** `dataset/raw/`
- **Dati puliti:** `dataset/processed/`
- **Previsioni:** `dataset/predicted/`