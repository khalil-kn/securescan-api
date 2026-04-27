# validators/url_validator.py

# This module answers one question: "Is this a valid URL we can analyze?"
# It's separate from models because validation logic can grow complex.
# You don't want 50 lines of regex inside a Pydantic model.

import re
from urllib.parse import urlparse

# Regex: matches an IPv4 address pattern
IP_PATTERN = re.compile(r"^\d{1,3}(\.\d{1,3}){3}$")


def validate_url(url: str) -> tuple[bool, str]:
    """
    Returns (is_valid, error_message).
    If valid, error_message is an empty string.

    Why return a tuple instead of raising an exception?
    Because the caller (service) can decide what to do with the result.
    Raising exceptions for flow control is a bad practice in validation layers.
    """
    
    if not url or not url.strip():
        return False, "URL cannot be empty."

    try:
        parsed = urlparse(url)
    except Exception:
        return False, "URL could not be parsed."

    if parsed.scheme not in ("http", "https"):
        return False, "URL must begin with http:// or https://"

    if not parsed.netloc:
        return False, "URL must contain a valid domain or host."

    return True, ""


def is_ip_address(hostname: str) -> bool:
    """
    Returns True if the hostname is a raw IPv4 address (e.g. 192.168.1.1).
    Why separate function? Because this logic is reusable — tomorrow
    you might check this in a different endpoint.
    """
    return bool(IP_PATTERN.match(hostname))