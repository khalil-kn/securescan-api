# main.py

# This is the application entry point.
# Its only job: create the FastAPI app and wire in the routers.
# Nothing else belongs here.

from fastapi import FastAPI
from api.endpoints import scan

app = FastAPI(
    title="SecureScan API",
    description="A rule-based URL risk analysis API.",
    version="0.1.0",
)

# Mount the scan router under /api/scan
# The endpoint itself adds /url/ — so the full path is /api/scan/url/
app.include_router(scan.router, prefix="/api/scan", tags=["scan"])