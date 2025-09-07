# tests/test_end_to_end.py
import requests
import time

BASE = "http://127.0.0.1:5000"

def test_index_up():
    r = requests.get(BASE + "/", timeout=10)
    assert r.status_code == 200
    assert "Order Form" in r.text or "E-commerce Order Form" in r.text

def test_run_test_endpoint():
    # This test assumes you have the server running (see README). The endpoint will run Selenium.
    r = requests.post(BASE + "/run-test", json={"headless": True}, timeout=120)
    assert r.status_code == 200
    data = r.json()
    assert "status" in data
    # Accept either pass or fail, but if fail show useful debug
    assert data["status"] == "pass", f"Automation failed: {data}"
