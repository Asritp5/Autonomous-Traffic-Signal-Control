import joblib
import pandas as pd

# Load the trained model
model = joblib.load("ml/model.pkl")


def predict_signal(ns_vehicles,ew_vehicles,ns_queue,ew_queue,ns_wait,
    ew_wait,ns_density,ew_density):
    # Prepare traffic information as a DataFrame
    input_data = pd.DataFrame([{
        "ns_vehicles": ns_vehicles,
        "ew_vehicles": ew_vehicles,
        "ns_queue": ns_queue,
        "ew_queue": ew_queue,
        "ns_wait": ns_wait,
        "ew_wait": ew_wait,
        "ns_density": ns_density,
        "ew_density": ew_density
    }])

    # Predict the signal decision
    prediction = model.predict(input_data)

    return prediction[0]

