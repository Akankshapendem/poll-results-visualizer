import pandas as pd
import numpy as np
import os

np.random.seed(42)

n = 500

data = {
    "Age": np.random.randint(18, 35, n),
    "Gender": np.random.choice(["Male", "Female"], n),
    "Study_Hours": np.random.randint(1, 10, n),
    "Preferred_Learning": np.random.choice(
        ["Online", "Offline", "Hybrid"], n
    ),
    "Satisfaction": np.random.choice(
        ["Low", "Medium", "High"], n, p=[0.2, 0.5, 0.3]
    ),
    "Stress_Level": np.random.choice(
        ["Low", "Medium", "High"], n
    ),
}

df = pd.DataFrame(data)

# Ensure folder exists
os.makedirs("data/raw", exist_ok=True)

df.to_csv("data/raw/survey_data.csv", index=False)

print("✅ Synthetic dataset generated at data/raw/survey_data.csv")