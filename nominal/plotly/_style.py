"""The style itself."""

from __future__ import annotations

TEMPLATE = "nominal"
"""Name the style is registered under in ``plotly.io.templates``."""

_GRID = "rgba(128, 128, 128, 0.2)"


def set_style() -> None:
    """Make Nominal's style the default for plotly figures.

    The style is wide and transparent, with faint gridlines and grey text, so plots sit
    on the page in both dark and light themes. Lines start at teal. It applies to every
    plotly figure made afterwards, including ``df.nom.wide().plot(backend="plotly")``.

    The style is registered as ``"nominal"`` (`TEMPLATE`) and layered on ``plotly_white``. To use it
    for one figure only, restore ``plotly.io.templates.default`` after calling this, and pass
    ``template="plotly_white+nominal"`` to that figure.

    Raises:
        ImportError: If plotly isn't installed (``pip install nominal[plotly]``).
    """
    try:
        import plotly.io as pio
        from plotly.colors import qualitative
    except ImportError as e:
        raise ImportError("nominal.plotly needs plotly: pip install nominal[plotly]") from e

    axis = dict(gridcolor=_GRID, linecolor=_GRID, zeroline=False)
    pio.templates[TEMPLATE] = dict(
        layout=dict(
            paper_bgcolor="rgba(0, 0, 0, 0)",
            plot_bgcolor="rgba(0, 0, 0, 0)",
            font=dict(color="#8a8a8a", family="Geist, sans-serif"),
            colorway=qualitative.Plotly[2:] + qualitative.Plotly[:2],  # teal first
            height=320,
            margin=dict(l=50, r=10, t=40, b=40),
            xaxis=axis,
            yaxis=axis,
            legend=dict(orientation="h", x=0, y=1.02, yanchor="bottom"),  # top left, clear of the toolbar
            hovermode="x unified",
        )
    )
    pio.templates.default = f"plotly_white+{TEMPLATE}"
