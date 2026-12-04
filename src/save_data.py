import json
from api_connection import get_air_quality_locations

# Get locations from OpenAQ
locations = get_air_quality_locations() 


# Save data in the data folder
with open("data/locations.json", "w", encoding="utf-8") as file:
    json.dump(locations, file, indent=4, ensure_ascii=False)

print("Daten erfolgreich gespeichert!")
print("Anzahl der Standorte:", len(locations))