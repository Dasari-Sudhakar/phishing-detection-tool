from detector.hybrid_detector import hybrid_detect

print("🔐 Phishing Detection Tool (Hybrid SOC Engine)")
print("Type 'exit' to quit\n")

while True:
    url = input("Enter URL to scan: ").strip()

    if url.lower() == "exit":
        print("Exiting tool...")
        break

    if not url:
        print("⚠️ Please enter a valid URL\n")
        continue

    result = hybrid_detect(url)

    print("\n--- Scan Result ---")
    print("URL:", result['url'])
    print("Rule Score:", result['rule_score'])
    print("Rule Verdict:", result['rule_verdict'])
    print("ML Prediction:", result['ml_prediction'])
    print("Final Verdict:", result['final_verdict'])
    print("-------------------\n")
