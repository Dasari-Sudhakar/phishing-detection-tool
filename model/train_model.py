import sys
import os

# Add project root to Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

print("🚀 train_model.py started")


import pandas as pd
from features.url_features import extract_features
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib

# Load dataset
df = pd.read_csv("data/phishing_urls.csv")

# Convert labels to numbers
df['Label'] = df['Label'].map({'good': 0, 'bad': 1})

# Extract features for all URLs
feature_list = []
for url in df['URL']:
    feature_list.append(extract_features(url))

X = pd.DataFrame(feature_list)
y = df['Label']

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Test model
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print("Model Accuracy:", accuracy)

# Save model
joblib.dump(model, "model/phishing_model.pkl")
print("Model saved successfully")
