import json
import os

import pytest

from app import create_app


@pytest.fixture
def client(tmp_path):
    app = create_app(str(tmp_path / "data.json"))
    return app.test_client(), app.config["DATA_FILE"]


VALID = {
    "name": "Ali Khan",
    "reg_no": "FA23-BSE-001",
    "title": "Assignment 3",
    "url": "https://github.com/ali/repo",
}


def test_valid_submission_saved(client):
    c, path = client
    r = c.post("/", data=VALID)
    assert r.status_code == 200
    assert b"saved successfully" in r.data
    assert len(json.load(open(path))) == 1


def test_missing_registration_number_rejected(client):
    c, path = client
    r = c.post("/", data={**VALID, "reg_no": ""})
    assert r.status_code == 400
    assert b"Registration number is required" in r.data
    assert not os.path.exists(path)


def test_invalid_url_rejected_and_not_saved(client):
    c, path = client
    r = c.post("/", data={**VALID, "url": "not-a-url"})
    assert r.status_code == 400
    assert b"Submission URL is invalid" in r.data
    assert not os.path.exists(path)
