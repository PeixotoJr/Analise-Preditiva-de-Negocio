import os
import pathlib

import pytest

RAIZ = pathlib.Path(__file__).resolve().parent.parent


@pytest.fixture(autouse=True)
def na_raiz(monkeypatch):
    """Todo teste começa na raiz do repositório."""
    monkeypatch.chdir(RAIZ)
    os.environ.setdefault("MPLBACKEND", "Agg")
