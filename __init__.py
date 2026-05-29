"""
tidygraph_python
================
A Python / matplotlib theme that replicates the tidygraph / ggplot2 visual style.

Quick start
-----------
    from tidygraph_python import apply_theme, PALETTE
    apply_theme()
    # … use matplotlib / seaborn as normal

Files
-----
tidygraph_theme.py      Core theme, palette, and helper functions
tidygraph_showcase.py   Demo script reproducing all 15 chart types
"""

from .tidygraph_theme import (
    apply_theme,
    style_axes,
    get_palette,
    add_significance_bracket,
    PALETTE,
    PALETTE_GRADIENT,
    SIG_COLOR,
)

__all__ = [
    "apply_theme",
    "style_axes",
    "get_palette",
    "add_significance_bracket",
    "PALETTE",
    "PALETTE_GRADIENT",
    "SIG_COLOR",
]
