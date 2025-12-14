from features.url_features import extract_features
from detector.rule_engine import rule_based_score, interpret_score

test_url = "http://secure-login-update.com/verify"

features = extract_features(test_url)
score = rule_based_score(features)
verdict = interpret_score(score)

print("URL:", test_url)
print("Features:", features)
print("Risk Score:", score)
print("Verdict:", verdict)
