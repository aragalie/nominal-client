from __future__ import annotations

import builtins
import sys
from typing import Any

import plotly.io as pio
import pytest

import nominal.plotly


def test_set_style() -> None:
    """set_style registers the nominal template (transparent, teal first) and makes it the default."""
    previous = pio.templates.default
    try:
        nominal.plotly.set_style()
        assert pio.templates.default == "plotly_white+nominal"
        layout = pio.templates["nominal"].layout
        assert layout.paper_bgcolor == "rgba(0, 0, 0, 0)"
        assert layout.colorway[0] == "#00CC96"  # teal first
    finally:
        pio.templates.default = previous


def test_import_is_light() -> None:
    """Importing nominal.plotly must not import plotly itself."""
    import subprocess

    code = "import sys, nominal.plotly; sys.exit('plotly' in sys.modules)"
    assert subprocess.run([sys.executable, "-c", code], check=False).returncode == 0


def test_missing_plotly_is_actionable(monkeypatch: pytest.MonkeyPatch) -> None:
    """Without plotly, set_style raises an ImportError that says to install nominal[plotly]."""
    real_import = builtins.__import__

    def fake(name: str, *args: Any, **kwargs: Any) -> Any:
        if name.startswith("plotly"):
            raise ImportError("no plotly")
        return real_import(name, *args, **kwargs)

    monkeypatch.setattr(builtins, "__import__", fake)
    with pytest.raises(ImportError, match=r"nominal\[plotly\]"):
        nominal.plotly.set_style()
