# Download one month of real taxi trips and save a clean sample to data.csv
import os
from urllib.request import urlretrieve
import pandas as pd

# Official trip records of the NYC Taxi & Limousine Commission (TLC)
URL = "https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2026-09.parquet"
RAW_FILE = "yellow_tripdata_2026-09.parquet"

# The original file is 67 MB, so download it only once
if not os.path.exists(RAW_FILE):
    print("Downloading...")
    urlretrieve(URL, RAW_FILE)

trips = pd.read_parquet(RAW_FILE)
print("Trips in the original file:", len(trips))

# Trip duration in minutes
duration = trips["tpep_dropoff_datetime"] - trips["tpep_pickup_datetime"]
trips["Duration"] = (duration.dt.total_seconds() / 60).round(1)
trips = trips.rename(columns={"trip_distance": "Distance", "fare_amount": "Fare"})

# Keep only regular trips (rate code 1) with reasonable values
clean = trips[
    (trips["RatecodeID"] == 1)
    & trips["Distance"].between(0.3, 30)
    & trips["Duration"].between(1, 120)
    & trips["Fare"].between(3, 200)
]
print("Trips after cleaning:", len(clean))

# 20,000 random trips are enough for training
sample = clean.sample(20000, random_state=42)
sample[["Distance", "Duration", "Fare"]].to_csv("data.csv", index=False)
print("Saved data.csv:", len(sample), "rows")
