import json
import requests
import pandas as pd
import time

def enrich_fire_data():
    print("Reading fire_data.json")
    with open("../frontend/src/fire_data.json", "r") as f:
        fires = json.load(f)

    #Sample size set to 50 for now
    sample_fires = fires[:50]
    enriched_results = []

    print(f"Enriching {len(sample_fires)} fire points with weather data")

    for fire in sample_fires:
        lat = fire['latitude']
        lon = fire['longitude']

        #API call to open mateo6 for current weather data
        weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m,wind_speed_10m"

        try:
            response = requests.get(weather_url)

            if response.status_code == 200:
                weather_data = response.json()['current']

                enriched_entry = {
                    **fire,
                    "temp": weather_data['temperature_2m'],
                    "humidity": weather_data['relative_humidity_2m'],
                    "wind_speed": weather_data['wind_speed_10m']
                }
        
                enriched_results.append(enriched_entry)
                print(f"Processed fire at {lat},{lon}")
            
            time.sleep(0.1)

        except Exception as e:
            print(f"Error processing {lat}: {e}")
        
    with open("../frontend/src/enriched_fire_data.json", "w") as f:
        json.dump(enriched_results, f, indent=4)

    print("\nSuccess!")

if __name__ == "__main__":
    enrich_fire_data()

