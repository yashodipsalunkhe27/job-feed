from fastapi.testclient import TestClient
from jobfeed.api import app

client = TestClient(app)


def test_jobs_endpoint():
    r = client.get("/jobs", params={"city": "Pune", "q": "analyst"})
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list)
    assert all(j["city"] == "Pune" and "analyst" in j["title"].lower() for j in data)
    dates = [j["posted_on"] for j in data]
    assert dates == sorted(dates, reverse=True)


def test_jobs_no_params():
    assert client.get("/jobs").status_code == 200
