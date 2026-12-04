from app.models import Link


def test_redirect_unknown_code_returns_404(client):
    response = client.get("/inconnu", follow_redirects=False)
    assert response.status_code == 404


def test_redirect_known_code_returns_302(client, db_session):
    db_session.add(Link(code="abc1234", target_url="https://www.google.com"))
    db_session.commit()
    response = client.get("/abc1234", follow_redirects=False)
    assert response.status_code == 302
    assert response.headers["location"] == "https://www.google.com"


def test_healthz(client):
    assert client.get("/healthz").json() == {"status": "ok"}


def test_readyz_returns_200_when_db_reachable(client):
    assert client.get("/readyz").status_code == 200
