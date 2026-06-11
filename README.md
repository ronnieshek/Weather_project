# Weather Tracker🌤️

A simple, interactive Python script to fetch real-time weather data for any city and save it to a CSV file.

## Features
- Interactive: Prompts you for a city name every time you run it.
- Detailed Output: Displays temperature, humidity, and weather conditions directly in your terminal.
- Data Logging: Automatically saves your weather history to a weather_data.csv file for later analysis.

## Getting Started

### Prerequisites
- Before running the script, ensure you have Python installed and the necessary libraries:
- pip install requests python-dotenv

### Setup
- Get an API Key from [Visual Crossing](https://www.visualcrossing.com/).
- Configure: Create a file named .env in the project folder and add your key like this: API_KEY=your_actual_api_key_here


### Usage
1. Clone this repository: git clone https://github.com/ronnieshek/Weather_project.git
- Open your terminal in the project folder.
- Run the script: python weather.py
- When prompted, type the name of the city you want to check (e.g., London).
- The terminal will display the current weather, and the data will be appended to weather_data.csv

