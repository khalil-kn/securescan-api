# main.py

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

from api.endpoints import scan
from core.exceptions import InvalidURLError
from models.error import ErrorResponse


# add these imports at the top
from core.middleware import LoggingMiddleware
from core.logger import logger


app = FastAPI(
    title="SecureScan API",
    description="A rule-based URL risk analysis API.",
    version="0.1.0",
)

# add this line after app = FastAPI(...)
app.add_middleware(LoggingMiddleware)

# add this line at the very bottom of main.py
logger.info("SecureScan API started successfully")


# --- Global Exception Handlers ---

@app.exception_handler(InvalidURLError)
async def invalid_url_handler(request: Request, exc: InvalidURLError):
    # Catches our custom InvalidURLError from the service layer
    return JSONResponse(
        status_code=422,
        content=ErrorResponse(
            code=422,
            message=str(exc)
        ).model_dump()
    )

@app.exception_handler(RequestValidationError)
async def validation_error_handler(request: Request, exc: RequestValidationError):
    # Catches Pydantic validation errors — missing fields, wrong types etc.
    # FastAPI raises this automatically before your code even runs
    return JSONResponse(
        status_code=422,
        content=ErrorResponse(
            code=422,
            message="Invalid request body. Make sure 'url' field is present and is a string."
        ).model_dump()
    )

@app.exception_handler(Exception)
async def generic_error_handler(request: Request, exc: Exception):
    # Catches anything else — unexpected crashes, bugs, anything unhandled
    # Never expose the real error message to the client in production
    return JSONResponse(
        status_code=500,
        content=ErrorResponse(
            code=500,
            message="An internal server error occurred."
        ).model_dump()
    )

# --- Routers ---

app.include_router(scan.router, prefix="/api/scan", tags=["scan"])
