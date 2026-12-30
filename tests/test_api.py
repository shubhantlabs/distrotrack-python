"""Basic API tests. Run with: python -m pytest tests/"""

import os
import tempfile

os.environ["DATABASE_PATH"] = os.path.join(tempfile.mkdtemp(), "test.db")

from app import create_app  # noqa: E402


def test_dashboard_and_api():
    client = create_app().test_client()
    assert client.get("/").status_code == 200
    assert client.get("/api/drivers").status_code == 200
    assert client.get("/api/stats").get_json()["orders"] >= 1
    created = client.post("/api/cities", json={"city": "Kolhapur"})
    assert created.status_code == 201
