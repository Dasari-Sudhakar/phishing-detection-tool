from features.url_features import extract_features

test_url = "http://secure-login-update.com/verify"

features = extract_features(test_url)
print("URL:", test_url)
print("Extracted Features:")
for k, v in features.items():
    print(f"{k}: {v}")
