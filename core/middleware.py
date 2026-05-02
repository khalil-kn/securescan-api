# core/middleware.py

# Middleware wraps every request. It runs before and after every endpoint.
# This is where we log incoming requests and outgoing responses.
#
# Why middleware and not logging inside each endpoint?
# Because you'd have to add logging to every endpoint you ever write.
# Middleware does it automatically for all of them, forever.

import time
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from core.logger import logger


class LoggingMiddleware(BaseHTTPMiddleware):
    """
    Logs every request and response passing through the API.
    Inherits from BaseHTTPMiddleware — Starlette's base class for middleware.
    """

    async def dispatch(self, request: Request, call_next):
        """
        dispatch() is called automatically for every request.

        'request'   → the incoming request object
        'call_next' → a function that passes the request to the actual endpoint
                      and returns the response. We control what happens
                      before and after we call it.
        """

        # --- Before the endpoint runs ---
        start_time = time.time()  # start the timer

        logger.info(
            f"REQUEST | {request.method} {request.url.path}"
        )

        # --- Let the endpoint run ---
        response = await call_next(request)

        # --- After the endpoint returns ---
        duration_ms = round((time.time() - start_time) * 1000, 2)

        logger.info(
            f"RESPONSE | {request.method} {request.url.path} "
            f"| status={response.status_code} | duration={duration_ms}ms"
        )

        return response