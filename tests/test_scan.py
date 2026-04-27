# tests/test_scan.py
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_high_risk_url():
    response = client.post("/api/scan/url/", json={"url": "http://192.168.1.1/login"})
    assert response.status_code == 200
    data = response.json()
    assert data["risk_level"] == "high"
    assert data["risk_score"] >= 70

def test_low_risk_url():
    response = client.post("/api/scan/url/", json={"url": "https://github.com/profile"})
    assert response.status_code == 200
    data = response.json()
    assert data["risk_level"] == "low"

def test_invalid_url_returns_422():
    response = client.post("/api/scan/url/", json={"url": ""})
    assert response.status_code == 422

def test_http_penalty_applied():
    response = client.post("/api/scan/url/", json={"url": "http://normalsite.com"})
    data = response.json()
    assert "uses http instead of https" in data["reasons"]