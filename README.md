# SecureScan API

A cybersecurity-focused REST API built with FastAPI that performs 
rule-based risk analysis on URLs.

## Features
- URL risk scoring (0–100)
- Risk level classification (low / medium / high)
- Detects HTTP usage, suspicious keywords, and IP-based URLs

## Tech Stack
- Python 3.10
- FastAPI
- Pydantic
- Pytest

## Project Structure
api_project/
├── api/endpoints/     # Route handlers
├── core/              # Configuration
├── models/            # Pydantic schemas
├── services/          # Business logic
├── validators/        # Input validation
└── tests/             # Pytest test suite

## Running locally
```bash
pip install fastapi uvicorn
uvicorn main:app --reload
```

## API Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /api/scan/url/ | Analyze a URL for risk |

## Example
Request:
```json
{ "url": "http://192.168.1.1/login" }
```
Response:
```json
{
  "url": "http://192.168.1.1/login",
  "risk_score": 75,
  "risk_level": "high",
  "reasons": [
    "uses http instead of https",
    "contains suspicious keyword: login",
    "uses an IP address instead of a domain name"
  ]
}
```