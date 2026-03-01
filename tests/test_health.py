def test_healthz(client):
    res = client.get("/healthz")
    assert res.status_code == 200
    json = res.get_json()
    assert json["status"] == "ok"

def test_readyz_mocked(client, monkeypatch):
    def fake_load(_):
        return {"ok": True}

    monkeypatch.setattr("app.app.loader.load", fake_load)

    res = client.get("/readyz")
    assert res.status_code == 200
    assert res.get_json()["status"] == "ready"
