# Ontologia del Sistema di Monitoraggio

## Descrizione
L'ontologia definisce le relazioni tra inquinanti, dati meteorologici, sensori e stazioni di monitoraggio. Sono stati introdotti concetti per rappresentare i **limiti di legge regionali** e le relative **categorie di allerta**.

## Classi Principali
- **Inquinante:** PM2.5, PM10, CO, SO2, NO2, O3.
- **DatiMeteorologici:** Temperatura, Umidità, Velocità del vento.
- **Sensore:** Strumenti per la raccolta dati.
- **StazioneDiMonitoraggio:** Siti di rilevamento.
- **Regione:** Aree amministrative con propri limiti di legge.
- **LimiteRegionale:** Valore soglia per un inquinante in una determinata regione.
- **CategoriaAllerta:** Livello di allerta associato alla qualità dell'aria.

## File Ontologici
- `ontology/air_quality_ontology.owl`
- `ontology/ontology_mapping.json`

## Esempi d'Uso
```python
from ontology.ontology_manager import OntologyManager

manager = OntologyManager('ontology/air_quality_ontology.owl')

# Limiti regionali per la Puglia
print(manager.regional_limits('Puglia'))

# Comuni che superano il limite di PM10
print(manager.municipalities_exceeding_limit('PM10'))
```

Questi metodi generano query SPARQL sull'ontologia per ottenere report utili al monitoraggio ambientale.

