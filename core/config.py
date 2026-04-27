# core/config.py



SUSPICIOUS_KEYWORDS = [
    "login",
    "verify",
    "account",
    "update",
    "secure",
    "bank",
]

# Weights: how much risk does each condition add?
SCORE_HTTP = 30          # Using HTTP instead of HTTPS is a significant risk signal
SCORE_KEYWORD = 20       # Each suspicious keyword adds this much
SCORE_IP_ADDRESS = 25      # IP-based URLs are a classic phishing indicator

MAX_SCORE = 100          # Never exceed this — cap at 100

# Risk level thresholds
RISK_THRESHOLDS = {
    "low":    (0, 39),
    "medium": (40, 69),
    "high":   (70, 100),
}