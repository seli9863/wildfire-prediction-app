# Real-Time Wildfire Predictor
A full-stack application using NASA satellite data and Machine Learning to predict wildfire risk.

## Tech Stack
Frontend: React, Mapbox GL, Vite
Backend: Python, Flask, NASA FIRMS API, Open-Meteo API
AI/ML: Scikit-Learn (Random Forest Regressor)

## How it Works
Data Scraping: Python scripts fetch NRT (Near Real-Time) fire data from NASA.
Enrichment: Coordinates are matched with live weather data (Temp/Humidity).
Prediction: A trained Random Forest model calculates a risk score.
Visualization: Interactive Mapbox UI displays active fires and AI analysis.