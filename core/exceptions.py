# core/exceptions.py

# Custom exception classes.
# Why not just use Python's built-in ValueError or Exception everywhere?
#
# Because named exceptions carry meaning.
# When you see `raise InvalidURLError` you immediately know what happened.
# When you see `raise ValueError` you know nothing — could be anything.
#
# This also lets you handle each exception type differently in your handler.

class InvalidURLError(Exception):
    """Raised when a URL fails validation."""
    pass

class ScanError(Exception):
    """Raised when something goes wrong during scanning."""
    pass