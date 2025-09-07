"""Utilità per interrogare gli endpoint pubblici di ARPA Puglia."""

from io import StringIO
from urllib.parse import urlencode
import pandas as pd

try:  # pragma: no cover - gestione in assenza di requests
    import requests
except Exception:  # in ambienti senza accesso a internet può non essere installata
    requests = None
    import urllib.request as _urlreq

    class _Resp:
        def __init__(self, data: bytes):
            self.text = data.decode("utf-8")

        def json(self):
            import json

            return json.loads(self.text)

        def raise_for_status(self):
            pass

    def _get(url, params=None, timeout=10):
        if params:
            url = f"{url}?{urlencode(params)}"
        with _urlreq.urlopen(url, timeout=timeout) as r:
            return _Resp(r.read())

    class _RequestsModule:
        get = staticmethod(_get)

    requests = _RequestsModule()

# Base URL per l'accesso agli open data di ARPA Puglia
BASE_API_URL = "https://dati.arpa.puglia.it"

def fetch_json(url: str, params: dict | None = None) -> pd.DataFrame:
    """Esegue una richiesta HTTP GET e interpreta il risultato come JSON.

    Parameters
    ----------
    url: str
        URL completo dell'endpoint da interrogare.
    params: dict | None
        Parametri di query opzionali.

    Returns
    -------
    pandas.DataFrame
        I dati restituiti dall'endpoint convertiti in DataFrame.
    """
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()

    # Gli endpoint CKAN restituiscono i dati sotto result.records
    if isinstance(data, dict) and "result" in data and "records" in data["result"]:
        return pd.DataFrame(data["result"]["records"])

    if isinstance(data, list):
        return pd.DataFrame(data)

    return pd.DataFrame([data])

def fetch_csv(url: str, params: dict | None = None) -> pd.DataFrame:
    """Scarica un file CSV da un endpoint pubblico di ARPA Puglia."""
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    return pd.read_csv(StringIO(response.text))

def get_air_quality_data(station_code: str, start: str, end: str) -> pd.DataFrame:
    """Recupera i dati sugli inquinanti atmosferici da ARPA Puglia.

    Parameters
    ----------
    station_code: str
        Codice della stazione di monitoraggio.
    start: str
        Data/ora di inizio nel formato ISO.
    end: str
        Data/ora di fine nel formato ISO.

    Returns
    -------
    pandas.DataFrame
        Un DataFrame con le misurazioni degli inquinanti.
    """
    endpoint = f"{BASE_API_URL}/api/qualita-aria"
    params = {
        "station": station_code,
        "start": start,
        "end": end,
        "format": "json",
    }
    try:
        df = fetch_json(endpoint, params=params)
        return df
    except Exception as exc:
        print(f"Errore nel recupero dati ARPA Puglia: {exc}")
        columns = ["timestamp", "location", "PM2.5", "PM10", "CO", "SO2", "NO2", "O3"]
        return pd.DataFrame(columns=columns)
