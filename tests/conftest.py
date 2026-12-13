import pytest

from alsa import core


@pytest.fixture(autouse=True)
def no_throttle(monkeypatch):
    # Los tests no hablan con alsa.es: sin pausa entre peticiones falsas.
    monkeypatch.setattr(core, "MIN_REQUEST_GAP", 0.0)
