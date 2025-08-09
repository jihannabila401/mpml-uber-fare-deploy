
import os
import joblib
import numpy as np
import pandas as pd
from flask import Flask, request, render_template

# Load trained pipeline (includes preprocessing + model)
MODEL_PATH = os.getenv("MODEL_PATH", "rf_model.pkl")
model = joblib.load(MODEL_PATH)

# Expected feature names (must match training)
FEATURES = ["distance_km","passenger_count","hour","dow","is_weekend","is_rush_hour"]

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return render_template("index.html", prediction=None)

@app.route("/", methods=["POST"])
def predict():
    try:
        # Read inputs from form
        vals = {
            "distance_km": float(request.form.get("distance_km", 0)),
            "passenger_count": int(request.form.get("passenger_count", 1)),
            "hour": int(request.form.get("hour", 12)),
            "dow": int(request.form.get("dow", 0)),
            "is_weekend": int(request.form.get("is_weekend", 0)),
            "is_rush_hour": int(request.form.get("is_rush_hour", 0)),
        }
        X = pd.DataFrame([vals], columns=FEATURES)
        # Predict using the saved pipeline
        pred = float(model.predict(X)[0])
        return render_template("index.html", prediction=pred, last_inputs=vals)
    except Exception as e:
        return render_template("index.html", prediction=None, error=str(e))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
