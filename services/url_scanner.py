# services/url_scanner.py

# This is the brain. All scoring logic lives here.
#
# The rule: your endpoint file should NOT know how scoring works.
# It should only know: "give me a URL, I'll give you a result."
# That's separation of concerns.


from urllib.parse import urlparse
from models.scan import ScanResponse
from validators.url_validator import validate_url, is_ip_address
from core.config import (
    SUSPICIOUS_KEYWORDS,
    SCORE_HTTP,
    SCORE_KEYWORD,
    SCORE_IP_ADDRESS,
    MAX_SCORE,
    RISK_THRESHOLDS,
)
from core.exceptions import InvalidURLError
from core.logger import logger          # ← import the shared logger


def determine_risk_level(score: int) -> str:
    for level, (low, high) in RISK_THRESHOLDS.items():
        if low <= score <= high:
            return level
    return "high"


def analyze_url(url: str) -> ScanResponse:
    is_valid, error = validate_url(url)

    if not is_valid:
        logger.warning(f"INVALID URL | url={url} | reason={error}")
        raise InvalidURLError(error)

    parsed = urlparse(url)
    score = 0
    reasons = []

    if parsed.scheme == "http":
        score += SCORE_HTTP
        reasons.append("uses http instead of https")

    url_lower = url.lower()
    for keyword in SUSPICIOUS_KEYWORDS:
        if keyword in url_lower:
            score += SCORE_KEYWORD
            reasons.append(f"contains suspicious keyword: {keyword}")

    hostname = parsed.hostname or ""
    if is_ip_address(hostname):
        score += SCORE_IP_ADDRESS
        reasons.append("uses an IP address instead of a domain name")

    score = min(score, MAX_SCORE)
    risk_level = determine_risk_level(score)

    # Log the completed scan result
    logger.info(f"SCAN COMPLETE | url={url} | score={score} | level={risk_level}")

    return ScanResponse(
        url=url,
        risk_score=score,
        risk_level=risk_level,
        reasons=reasons if reasons else ["no risk factors detected"],
    )