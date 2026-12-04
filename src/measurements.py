

import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENAQ_API_KEY")

BASE_URL = "https://api.openaq.org/v3/sensors"

headers = {
    "X-API-Key": API_KEY
}

# Read sensor data
with open("data/sensors.json", "r", encoding="utf-8") as file:
    sensors = json.load(file)

all_measurements = []

for sensor in sensors:

    sensor_id = sensor["sensor_id"]

    url = f"{BASE_URL}/{sensor_id}/measurements"

    params = {
        "limit": 10
    }

    response = requests.get(
        url,
        headers=headers,
        params=params,
        timeout=30
    )

    if response.status_code == 200:
        results = response.json()["results"]

        for item in results:
            all_measurements.append({
                "location_name": sensor["location_name"],
                "parameter": sensor["parameter"],
                "value": item["value"],
                "unit": sensor["units"],
                "date": item["period"]["datetimeFrom"]["utc"]
            })

    else:
        print("Fehler bei Sensor:", sensor_id, response.status_code)

# Save measurements
with open("data/measurements.json", "w", encoding="utf-8") as file:
    json.dump(
        all_measurements,
        file,
        indent=4,
        ensure_ascii=False
    )

print("Messdaten erfolgreich gespeichert!")
print("Anzahl der Messwerte:", len(all_measurements))