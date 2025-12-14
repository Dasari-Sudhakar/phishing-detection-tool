import re
from urllib.parse import urlparse

def extract_features(url):
    features = {}

    # Length of URL
    features['url_length'] = len(url)

    # Count of dots
    features['dot_count'] = url.count('.')

    # Presence of '@'
    features['has_at'] = 1 if '@' in url else 0

    # HTTPS check
    features['has_https'] = 1 if url.startswith('https') else 0

    # IP address in URL
    features['has_ip'] = 1 if re.search(r'\d+\.\d+\.\d+\.\d+', url) else 0

    # Suspicious words
    suspicious_words = ['login', 'verify', 'update', 'secure', 'bank']
    features['suspicious_words'] = 1 if any(word in url.lower() for word in suspicious_words) else 0

    return features
