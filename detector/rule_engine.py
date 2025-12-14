def rule_based_score(features):
    score = 0

    # Basic rules
    if features['url_length'] > 75:
        score += 20

    if features['dot_count'] > 4:
        score += 15

    if features['has_at'] == 1:
        score += 25

    if features['has_https'] == 0:
        score += 15

    if features['has_ip'] == 1:
        score += 40  # very strong indicator

    if features['suspicious_words'] == 1:
        score += 20

    # 🔥 SOC-style compound rules
    if features['suspicious_words'] == 1 and features['has_https'] == 0:
        score += 25  # credential harvesting pattern

    if features['url_length'] > 75 and features['dot_count'] > 4:
        score += 20  # obfuscation pattern

    return score


def interpret_score(score):
    if score >= 50:
        return "🚨 PHISHING"
    elif score >= 25:
        return "⚠️ SUSPICIOUS"
    else:
        return "✅ SAFE"
