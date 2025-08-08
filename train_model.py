import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
import joblib

# Load dataset
df = pd.read_csv("student-mat.csv")

# Create binary target for high alcohol use
df['alcohol_use'] = df['Dalc'] + df['Walc']
df['high_alcohol'] = (df['alcohol_use'] > 6).astype(int)

# Prepare features and target
X = df.drop(columns=['Dalc', 'Walc', 'alcohol_use', 'high_alcohol'])
y = df['high_alcohol']

# One-hot encoding for categorical variables
X_encoded = pd.get_dummies(X)

# Scale features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X_encoded)

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)

# Train the model
rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
rf_model.fit(X_train, y_train)

# Evaluation
y_pred = rf_model.predict(X_test)
print(classification_report(y_test, y_pred))

# Save model
joblib.dump(rf_model, "student_alcohol_model.pkl")
print("Model saved as student_alcohol_model.pkl")
