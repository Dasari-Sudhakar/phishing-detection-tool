from detector.hybrid_detector import hybrid_detect

test_url = "http://secure-login-update.com/verify"

result = hybrid_detect(test_url)

print("URL:", result['url'])
print("Features:", result['features'])
print("Rule Score:", result['rule_score'])
print("Rule Verdict:", result['rule_verdict'])
print("ML Prediction:", result['ml_prediction'])
print("Final Verdict:", result['final_verdict'])
