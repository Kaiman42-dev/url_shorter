

def test_create_link_returns_201(client):
    response = client.post("/links", json={"target_url": "https://exemple.fr/"})
    assert response.status_code == 201
    body = response.json()
    assert len(body["code"]) == 7
    assert body["target_url"] == "https://exemple.fr/"


def test_create_link_rejects_invalid_url(client):
    response = client.post("/links", json={"target_url": "pas-une-url-valide"})
    assert response.status_code == 422