"""
Part 2: Basic API Testing

This test suite validates core REST API behaviors (GET, POST, and error handling)
using the public JSONPlaceholder API.

Run with:
    pytest -v
"""

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


class TestJSONPlaceholderAPI:
    """Basic API tests for JSONPlaceholder"""

    def test_get_user_success(self):
        """GET /users/1 should return valid user data"""
        resp = requests.get(f"{BASE_URL}/users/1", timeout=10)
        assert resp.status_code == 200, f"Expected 200, got {resp.status_code}"

        data = resp.json()
        for field in ("id", "name", "email"):
            assert field in data, f"Missing field: {field}"

    def test_create_post(self):
        """POST /posts should create a new post and return the same data"""
        payload = {"title": "test title", "body": "test body", "userId": 1}
        resp = requests.post(f"{BASE_URL}/posts", json=payload, timeout=10)

        assert resp.status_code == 201, f"Expected 201, got {resp.status_code}"
        data = resp.json()

        # JSONPlaceholder echoes back sent data
        for key in payload:
            assert data[key] == payload[key]
        assert "id" in data, "Response missing generated id"

    def test_nonexistent_user(self):
        """GET /users/999 should return 404"""
        resp = requests.get(f"{BASE_URL}/users/999", timeout=10)
        assert resp.status_code == 404, f"Expected 404, got {resp.status_code}"
