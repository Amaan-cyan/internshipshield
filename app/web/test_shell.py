from fastapi.testclient import TestClient

from app.web.main import SCREENS, app

client = TestClient(app)


def test_home_loads_with_all_screens():
    response = client.get("/")
    assert response.status_code == 200
    for screen in SCREENS:
        assert screen["title"] in response.text
        assert screen["path"] in response.text


def test_each_screen_is_an_empty_state():
    for screen in SCREENS:
        response = client.get(screen["path"])
        assert response.status_code == 200
        assert screen["title"] in response.text
        assert "Nothing here yet" in response.text


def test_static_css_served():
    response = client.get("/static/app.css")
    assert response.status_code == 200
    assert "--accent" in response.text
