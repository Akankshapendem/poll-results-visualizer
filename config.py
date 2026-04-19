import os

# Base directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Data paths
RAW_DATA_PATH = os.path.join(BASE_DIR, "data", "raw", "survey_data.csv")
PROCESSED_DATA_PATH = os.path.join(BASE_DIR, "data", "processed", "cleaned_data.csv")

# App settings
APP_TITLE = "📊 Poll Results Visualizer"

# Columns (helps avoid typos)
COLUMNS = {
    "age": "Age",
    "gender": "Gender",
    "study_hours": "Study_Hours",
    "learning": "Preferred_Learning",
    "satisfaction": "Satisfaction",
}