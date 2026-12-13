"""Tests offline de open_checkout: el JS que se ejecuta en Chrome con el bus y la tarifa elegidos."""

import json

from alsa import checkout
from alsa.checkout import Selection

SCRIPTS: list[str] = []


class FakeTab:
    def __init__(self, ws_url: str):
        pass

    def call(self, method: str, **params) -> dict:
        return {}

    def wait_for_checkout(self) -> None:
        pass

    def evaluate(self, script: str) -> dict:
        SCRIPTS.append(script)
        return {"index": 0, "package": "Básica"}

    def navigate(self, url: str) -> None:
        pass

    def close(self) -> None:
        pass


class FakeTarget:
    def json(self) -> dict:
        return {"webSocketDebuggerUrl": "ws://127.0.0.1/devtools"}


def test_open_checkout_escapa_parada_y_tarifa_en_el_js(monkeypatch):
    SCRIPTS.clear()
    monkeypatch.setattr(checkout, "find_chrome", lambda: "/chrome")
    monkeypatch.setattr(checkout, "_start_chrome", lambda chrome: 9222)
    monkeypatch.setattr(checkout.curl_requests, "request", lambda *args, **kwargs: FakeTarget())
    monkeypatch.setattr(checkout, "_Tab", FakeTab)
    stop, package = '1"); alert("x', 'P\\"1'

    checkout.open_checkout(Selection("90155", "90186", "21/12/2026", 1, 1766273400000, stop, package))

    script = SCRIPTS[0]
    assert f"String(j.originId) === {json.dumps(stop)})" in script
    assert f"const wanted = {json.dumps(package)};" in script
