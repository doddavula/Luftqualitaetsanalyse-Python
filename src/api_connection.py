
import os
import requests
from dotenv import load_dotenv

# API-Schlüssel laden
load_dotenv()

API_KEY = os.getenv("OPENAQ_API_KEY")

BASE_URL = "https://api.openaq.org/v3/locations"

headers = {
    "X-API-Key": API_KEY
}

params = {
    "iso": "DE",
    "limit": 10,
    "page": 1
}

def get_air_quality_locations():

    if not API_KEY:
        raise ValueError("OPENAQ_API_KEY fehlt in der .env-Datei.")

    try:
        response = requests.get(
            BASE_URL,
            headers=headers,
            params=params,
            timeout=30
        )

        response.raise_for_status()

        data = response.json()

        print("API-Verbindung erfolgreich!")
        print("Anzahl der gefundenen Standorte:",
              data["meta"]["found"])

        return data["results"]

    except requests.exceptions.RequestException as error:
        print("API-Fehler:", error)
        return []

if __name__ == "__main__":
    locations = get_air_quality_locations()

    for location in locations:
        print(location.get("name"))
