import re
from urllib.parse import urlparse

def detect_phishing(url):
    score = 0

    suspicious_words = [
        "login", "verify", "secure", "update",
        "bank", "account", "paypal"
    ]

    # HTTPS Check
    if not url.startswith("https://"):
        score += 1

    # IP Address Check
    ip_pattern = r'(\d{1,3}\.){3}\d{1,3}'
    if re.search(ip_pattern, url):
        score += 2

    # Suspicious Words Check
    for word in suspicious_words:
        if word in url.lower():
            score += 1

    # URL Length Check
    if len(url) > 75:
        score += 1

    # Result
    if score >= 3:
        return "⚠️ Phishing Website Detected"
    else:
        return "✅ Safe Website"

url = input("Enter Website URL: ")
print(detect_phishing(url))