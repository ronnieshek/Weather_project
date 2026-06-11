from dotenv import load_dotenv
from pathlib import Path
import os
import csv
import requests

# 1. Load the variables from the .env file
env_path = Path('.') / '.env'
load_dotenv(dotenv_path=env_path)

# 2. Get the API key from the environment variables
API_KEY = os.getenv("API_KEY")
print(f"Debug: The API key found is: {API_KEY}")

if not API_KEY:
    print("CRITICAL ERROR: API_KEY is None! Check your .env file.")
    exit()  # Stop the script if the key is missing

CITY = input("Enter the city name: ")
URL = f"https://weather.visualcrossing.com/VisualCrossingWebServices/rest/services/timeline/{CITY}?unitGroup=metric&key={API_KEY}&contentType=json"
FILENAME = "weather_data.csv"


def fetch_weather():
    try:
        response = requests.get(URL)
        response.raise_for_status()  # Check for HTTP errors
        return response.json()
    except Exception as e:
        print(f"Error fetching data: {e}")
        return None


def save_to_csv(data):
    if not data:
        return

    # Extract relevant fields
    weather_info = {
        "timestamp": data["currentConditions"]["datetime"],
        "city": data["resolvedAddress"],
        "temp_c": data["currentConditions"]["temp"],
        "condition": data["currentConditions"]["conditions"],
        "humidity": data["currentConditions"]["humidity"]
    }

    # Write to CSV
    file_exists = os.path.isfile(FILENAME)

    with open(FILENAME, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=weather_info.keys())

        # Write header only if the file is new
        if not file_exists:
            writer.writeheader()

        writer.writerow(weather_info)

    print(f"--- Weather in {weather_info['city']} ---")
    print(f"Temperature: {weather_info['temp_c']}°C")
    print(f"Humidity: {weather_info['humidity']}%")
    print(f"Conditions: {weather_info['condition']}")
    print(f"Data saved to {FILENAME}")


if __name__ == "__main__":
    weather_data = fetch_weather()
    save_to_csv(weather_data)
