# api/endpoints/scan.py

# Notice how thin this file is. That's intentional.
# The endpoint does exactly three things:
#   1. Accept a request (FastAPI + Pydantic handle validation)
#   2. Call the service
#   3. Return the result
#

# no more try/except here.
# The global handler in main.py catches everything.

from fastapi import APIRouter
from models.scan import ScanRequest, ScanResponse
from services.url_scanner import analyze_url

router = APIRouter()

@router.post("/url/", response_model=ScanResponse)
async def scan_url(request: ScanRequest) -> ScanResponse:
    return analyze_url(request.url)