import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
import joblib

# 1. Load CSV files (they are comma-separated)
mat = pd.read_csv("student-mat.csv")
por = pd.read_csv("student-por.csv")

# 2. Merge on common columns
merge_keys = [
    'school', 'sex', 'age', 'address', 'famsize', 'Pstatus',
    'Medu', 'Fedu', 'Mjob', 'Fjob', 'reason', 'guardian'
]

merged = pd.merge(mat, por, on=merge_keys, suffixes=('_mat', '_por'))

# 3. Target variable: Alcohol Consumption
# Let's define "high risk" if weekday or weekend alcohol > 3
merged["high_risk_alcohol"] = ((merged["Dalc_mat"] + merged["Walc_mat"]) / 2) > 3
merged["high_risk_alcohol"] = merged["high_risk_alcohol"].astype(int)

# 4. Features to use (you can expand later)
features = [
    'age', 'Medu', 'Fedu', 'traveltime_mat', 'studytime_mat',
    'failures_mat', 'goout_mat', 'health_mat', 'absences_mat'
]

X = merged[features]
y = merged["high_risk_alcohol"]

# 5. Split & scale
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)

# 6. Train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train_scaled, y_train)

# 7. Save model and scaler
joblib.dump(model, "student_alcohol_model.pkl")
joblib.dump(scaler, "student_alcohol_scaler.pkl")

print("✅ Model and scaler saved successfully!")
