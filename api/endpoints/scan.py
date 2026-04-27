# api/endpoints/scan.py

# Notice how thin this file is. That's intentional.
# The endpoint does exactly three things:
#   1. Accept a request (FastAPI + Pydantic handle validation)
#   2. Call the service
#   3. Return the result
#


from fastapi import APIRouter, HTTPException
from models.scan import ScanRequest, ScanResponse
from services.url_scanner import analyze_url

router = APIRouter()


@router.post("/url/", response_model=ScanResponse)
async def scan_url(request: ScanRequest) -> ScanResponse:
    """
    POST /api/scan/url/
    Accepts a URL and returns a structured risk analysis.
    """
    try:
        result = analyze_url(request.url)
        return result
    except ValueError as e:
        # ValueError from our validator → 422 Unprocessable Entity
        # This is the correct HTTP status for invalid input content
        raise HTTPException(status_code=422, detail=str(e))