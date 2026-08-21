import pandas as pd
import joblib
from sklearn.tree import DecisionTreeClassifier

# -----------------------------------------
# Read feature data
# -----------------------------------------
df = pd.read_csv("data/covid_features.csv")

# -----------------------------------------
# ML features
# -----------------------------------------
X = df[
    [
        "Age",
        "Temperature",
        "HeartRate",
        "OxygenLevel",
        "CoughDays",
        "Comorbidity",
        "TemperatureAboveNormal",
        "LowOxygen",
        "LongCough"
    ]
]

# -----------------------------------------
# Target
# -----------------------------------------
y = df["HighRisk"]

# -----------------------------------------
# Train model
# -----------------------------------------
model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X, y)

# -----------------------------------------
# Save model
# -----------------------------------------
joblib.dump(model, "models/covid_model.pkl")

print("COVID model training completed")
print("Model saved as covid_model.pkl")
