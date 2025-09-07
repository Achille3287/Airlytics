# Descrizione dei Modelli

## Modello Principale: Random Forest Regressor

- **Tipo:** Regressione
- **Ricerca di iperparametri:** `GridSearchCV` su `n_estimators` \[50, 100, 200\] e
  `max_depth` \[None, 10, 20\]. I parametri ottimali e le metriche vengono
  salvati in `models/model_metadata.json`.

## Altri Modelli:
- **Support Vector Machines (SVM)**
- **XGBoost**

## Valutazione dei Modelli
- Le metriche sono salvate in `evaluation_reports/` e comprendono:
  - **MAE (Mean Absolute Error)**
  - **MSE (Mean Squared Error)**
  - **R² (Coefficient of Determination)**
