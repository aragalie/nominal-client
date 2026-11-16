"""A plotly style for Nominal plots.

Needs plotly: ``pip install nominal[plotly]``. Importing this module doesn't import plotly;
`set_style` does.
"""

from nominal.plotly._style import TEMPLATE, set_style

__all__ = ["TEMPLATE", "set_style"]
