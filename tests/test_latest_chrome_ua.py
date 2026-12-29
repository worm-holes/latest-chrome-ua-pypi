import latest_chrome_ua
from latest_chrome_ua import latest_chrome_ua, latest_chrome_ver


class FakeResp:
    def __init__(self, text):
        self.text = text

    def raise_for_status(self):
        pass


def fake_get(text):
    def _get(*args, **kwargs):
        return FakeResp(text)

    return _get


def test_stable_version(monkeypatch):
    monkeypatch.setattr(latest_chrome_ua.requests, "get", fake_get("139.0.6998.166\n"))
    assert latest_chrome_ver(refresh=True) == "139.0.0.0"


def test_full_version(monkeypatch):
    monkeypatch.setattr(latest_chrome_ua.requests, "get", fake_get("139.0.6998.166\n"))
    assert latest_chrome_ver(stable=False, refresh=True) == "139.0.6998.166"


def test_ua_format(monkeypatch):
    monkeypatch.setattr(latest_chrome_ua.requests, "get", fake_get("139.0.6998.166\n"))
    ua = latest_chrome_ua(refresh=True)
    assert ua == (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36"
    )


def test_cache(monkeypatch):
    calls = {"n": 0}

    def counting_get(*args, **kwargs):
        calls["n"] += 1
        return FakeResp("140.0.7000.1\n")

    monkeypatch.setattr(latest_chrome_ua.requests, "get", counting_get)
    assert latest_chrome_ver(refresh=True) == "140.0.0.0"
    assert latest_chrome_ver() == "140.0.0.0"  # served from cache
    assert calls["n"] == 1
