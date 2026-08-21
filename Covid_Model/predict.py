import pandas as pd
import joblib

# -----------------------------------------
# Load trained model
# -----------------------------------------
model = joblib.load("models/covid_model.pkl")

# -----------------------------------------
# New patient
# -----------------------------------------
patient = pd.DataFrame({
    "Age": [68],
    "Temperature": [39.1],
    "HeartRate": [104],
    "OxygenLevel": [90],
    "CoughDays": [7],
    "Comorbidity": [1],
    "TemperatureAboveNormal": [1],
    "LowOxygen": [1],
    "LongCough": [1]
})

# -----------------------------------------
# Prediction
# -----------------------------------------
prediction = model.predict(patient)

# -----------------------------------------
# Result
# -----------------------------------------
if prediction[0] == 0:
    print("Prediction: LOW RISK")
else:
    print("Prediction: HIGH RISK")
