from urllib.parse import urlparse

def check_url(url):
    score = 0
    reasons = []

    parsed = urlparse(url)

    if "@" in url:
        score += 20
        reasons.append("URL contains @ symbol")

    if len(url) > 75:
        score += 15
        reasons.append("URL is unusually long")

    if "-" in parsed.netloc:
        score += 10
        reasons.append("Domain contains hyphen")

    if parsed.scheme != "https":
        score += 10
        reasons.append("URL does not use HTTPS")

    if any(char.isdigit() for char in parsed.netloc):
        score += 10
        reasons.append("Domain contains numbers")

    if score >= 30:
        result = "Potential Phishing URL"
    else:
        result = "Likely Safe URL"

    return result, score, reasons