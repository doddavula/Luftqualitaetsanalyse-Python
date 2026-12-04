import requests
import os
import json
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENAQ_API_KEY")
BASE_URL = "https://api.openaq.org/v3/locations"

headers = {
    "X-API-Key": API_KEY
}

# Read saved locations
with open("data/locations.json", "r", encoding="utf-8") as file:
    locations = json.load(file)

all_sensors = []

for location in locations:
    location_id = location["id"]

    url = f"{BASE_URL}/{location_id}/sensors"

    response = requests.get(url, headers=headers, timeout=30)
    response.raise_for_status()

    sensors = response.json()["results"]

    for sensor in sensors:
        all_sensors.append({
            "location_id": location_id,
            "location_name": location["name"],
            "sensor_id": sensor["id"],
            "parameter": sensor["parameter"]["name"],
            "units": sensor["parameter"]["units"]
        })

# Save sensor data
with open("data/sensors.json", "w", encoding="utf-8") as file:
    json.dump(all_sensors, file, indent=4, ensure_ascii=False)

print("Sensordaten erfolgreich gespeichert!")
print("Anzahl der Sensoren:", len(all_sensors))