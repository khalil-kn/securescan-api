# services/url_scanner.py

# This is the brain. All scoring logic lives here.
#
# The rule: your endpoint file should NOT know how scoring works.
# It should only know: "give me a URL, I'll give you a result."
# That's separation of concerns.

from urllib.parse import urlparse
from models.scan import ScanResponse
from validators.url_validator import validate_url, is_ip_address
from core.exceptions import *


from core.config import (
    SUSPICIOUS_KEYWORDS,
    SCORE_HTTP,
    SCORE_KEYWORD,
    SCORE_IP_ADDRESS,
    MAX_SCORE,
    RISK_THRESHOLDS,
)


def determine_risk_level(score: int) -> str:
    """
    Maps a numeric score to a risk level string.
    Uses config thresholds — no magic numbers here.
    """
    for level, (low, high) in RISK_THRESHOLDS.items():
        if low <= score <= high:
            return level
    return "high"  # Fallback — should never happen if thresholds cover 0–100


def analyze_url(url: str) -> ScanResponse:
    """
    Core analysis function.
    Accepts a raw URL string, returns a fully-formed ScanResponse.

    Why return ScanResponse directly from the service?
    Because the endpoint doesn't need to construct response objects —
    it just passes the service's output straight to FastAPI.
    """
    is_valid, error = validate_url(url)
    if not is_valid:
        # We raise ValueError here — the endpoint will catch this
        # and convert it to a proper HTTP 422 response.
        raise ValueError(error)

    parsed = urlparse(url)
    score = 0
    reasons = []

    # Rule 1: HTTP instead of HTTPS
    if parsed.scheme == "http":
        score += SCORE_HTTP
        reasons.append("uses http instead of https")

    # Rule 2: Suspicious keywords in the URL
    url_lower = url.lower()
    for keyword in SUSPICIOUS_KEYWORDS:
        if keyword in url_lower:
            score += SCORE_KEYWORD
            reasons.append(f"contains suspicious keyword: {keyword}")

    # Rule 3: IP address instead of domain name
    hostname = parsed.hostname or ""
    if is_ip_address(hostname):
        score += SCORE_IP_ADDRESS
        reasons.append("uses an IP address instead of a domain name")

    # Cap the score
    score = min(score, MAX_SCORE)

    return ScanResponse(
        url=url,
        risk_score=score,
        risk_level=determine_risk_level(score),
        reasons=reasons if reasons else ["no risk factors detected"],
    )