import requests
import json
import os
import csv
import io
import time
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()
API_KEY = os.getenv("NASA_API_KEY")

def fetch_fire_data():
    #NASA MAPS DATA FOR ACTIVE FIRES IN THE US IN THE LAST 24 HOURS
    coords = "-125,24,-66,49"
    # The absolute structure for 2026: /api/area/csv/[KEY]/[SOURCE]/[COORDS]/[DAYS]
    url = f"https://firms.modaps.eosdis.nasa.gov/api/area/csv/{API_KEY}/MODIS_NRT/-109,37,-102,41/3"

    print(f"Requesting data from NASA FIRMS...")
    response = requests.get(url)

    if response.status_code == 200:
        with open("fire_data.csv", "w") as f:
            f.write(response.text)
        print("Saved 24h of US fire data to fire_data.csv")

        #Convert CSV to JSON for website readability
        csv_reader = csv.DictReader(io.StringIO(response.text))
        fire_list = [row for row in csv_reader]

        with open("../frontend/src/enriched_fire_data.json", "w") as f:
            json.dump(fire_list, f, indent =4)
        print("Saved fire_data.json for React Frontend")

    else:
        print(f"Failed to get data. Error: {response.status_code}")

if __name__ == "__main__":
    while True:
        fetch_fire_data()
        print("Data updated. Waiting 1 hour for next satellite pass...")
        time.sleep(3600) # Sleep for 3600 seconds (1 hour)