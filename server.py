# Run with: python -m uvicorn server:app --reload
from fastapi import FastAPI, Query
import joblib
import pandas as pd

app = FastAPI(title="Taxi Fare API")

# Load the saved model once, when the server starts
model = joblib.load("model.pkl")


# Home page: how to use the API
@app.get("/")
def home():
    return {
        "message": "NYC Taxi Fare Predictor",
        "example": "/predict?distance=3&duration=15",
    }


# Predict the fare of one trip.
# The limits are the range of the training data, other values return error 422
@app.get("/predict")
def predict(
    distance: float = Query(ge=0.3, le=30, description="Distance in miles"),
    duration: float = Query(ge=1, le=120, description="Duration in minutes"),
):
    trip = pd.DataFrame({"Distance": [distance], "Duration": [duration]})
    fare = model.predict(trip)[0]
    return {
        "Distance": distance,
        "Duration": duration,
        "Predicted Fare": round(float(fare), 2),
    }


# Show what the model learned
@app.get("/model")
def model_info():
    return {
        "type": "LinearRegression",
        "base price": round(float(model.intercept_), 2),
        "price per mile": round(float(model.coef_[0]), 2),
        "price per minute": round(float(model.coef_[1]), 2),
    }
