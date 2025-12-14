import sys
import os
import joblib
import pandas as pd

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from features.url_features import extract_features
from detector.rule_engine import rule_based_score, interpret_score

# Load ML model
model = joblib.load("model/phishing_model.pkl")


def hybrid_detect(url):
    # Extract features
    features = extract_features(url)

    # Rule-based score
    rule_score = rule_based_score(features)
    rule_verdict = interpret_score(rule_score)

    # ML prediction
    X = pd.DataFrame([features])
    ml_pred = model.predict(X)[0]  # 0 = legit, 1 = phishing

    # Final decision logic
    if ml_pred == 1 or rule_score >= 50:
        final = "🚨 PHISHING"
    elif rule_score >= 30:
        final = "⚠️ SUSPICIOUS"
    else:
        final = "✅ SAFE"

    return {
        "url": url,
        "features": features,
        "rule_score": rule_score,
        "rule_verdict": rule_verdict,
        "ml_prediction": "PHISHING" if ml_pred == 1 else "LEGIT",
        "final_verdict": final
    }
