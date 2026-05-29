"""
tidygraph_theme.py
==================
A Python / matplotlib replication of the tidygraph / ggplot2 visual style.

Usage
-----
    from tidygraph_theme import apply_theme, PALETTE, PALETTE_GRADIENT
    apply_theme()          # call once at the top of your script
    # … then use matplotlib / seaborn as normal

The companion script  tidygraph_showcase.py  reproduces all 15 chart types
shown in the reference image.
"""

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

# ── Colour palette ────────────────────────────────────────────────────────────
# Primary discrete palette (matches the blue / orange / yellow / teal scheme)
PALETTE = [
    "#4E79A7",   # steel blue
    "#F28E2B",   # orange
    "#E6C229",   # golden yellow
    "#76B7B2",   # teal
    "#59A14F",   # green
    "#EDC948",   # light yellow
    "#B07AA1",   # purple
    "#FF9DA7",   # pink
    "#9C755F",   # brown
    "#BAB0AC",   # grey
]

# Gradient palette used for multi-series ribbon / area charts (blue → orange)
PALETTE_GRADIENT = [
    "#1B4F8A", "#2E6FAD", "#4E79A7", "#76B7B2",
    "#A8D5BA", "#E6C229", "#F28E2B", "#D94F00",
]

# Significance annotation colours
SIG_COLOR = "#333333"

# ── Theme definition ──────────────────────────────────────────────────────────
_THEME = {
    # Figure
    "figure.facecolor":        "white",
    "figure.dpi":              150,
    # Axes
    "axes.facecolor":          "white",
    "axes.edgecolor":          "#AAAAAA",
    "axes.linewidth":          0.8,
    "axes.spines.top":         False,
    "axes.spines.right":       False,
    "axes.spines.left":        True,
    "axes.spines.bottom":      True,
    "axes.prop_cycle":         mpl.cycler(color=PALETTE),
    "axes.titlesize":          10,
    "axes.titleweight":        "normal",
    "axes.labelsize":          9,
    "axes.labelcolor":         "#333333",
    "axes.titlepad":           6,
    # Grid
    "axes.grid":               True,
    "axes.grid.axis":          "y",
    "grid.color":              "#E5E5E5",
    "grid.linewidth":          0.6,
    "grid.linestyle":          "-",
    # Ticks
    "xtick.direction":         "out",
    "ytick.direction":         "out",
    "xtick.major.size":        3,
    "ytick.major.size":        3,
    "xtick.minor.size":        0,
    "ytick.minor.size":        0,
    "xtick.color":             "#555555",
    "ytick.color":             "#555555",
    "xtick.labelsize":         8,
    "ytick.labelsize":         8,
    # Lines & markers
    "lines.linewidth":         1.5,
    "lines.markersize":        5,
    # Legend
    "legend.frameon":          False,
    "legend.fontsize":         8,
    "legend.title_fontsize":   9,
    # Font
    "font.family":             "sans-serif",
    "font.sans-serif":         ["DejaVu Sans", "Arial", "Helvetica", "Liberation Sans"],
    "font.size":               9,
    "text.color":              "#333333",
    # Saving
    "savefig.bbox":            "tight",
    "savefig.facecolor":       "white",
    "savefig.dpi":             150,
}


def apply_theme():
    """Apply the tidygraph matplotlib theme globally."""
    mpl.rcParams.update(_THEME)


def get_palette(n: int = None, gradient: bool = False) -> list:
    """Return *n* colours from the palette (cycling if needed)."""
    base = PALETTE_GRADIENT if gradient else PALETTE
    if n is None:
        return base
    return [base[i % len(base)] for i in range(n)]


# ── Convenience helpers ───────────────────────────────────────────────────────
def add_significance_bracket(ax, x1, x2, y, h, text, color=SIG_COLOR, lw=0.8):
    """Draw a significance bracket between two x positions."""
    ax.plot([x1, x1, x2, x2], [y, y + h, y + h, y], lw=lw, color=color)
    ax.text((x1 + x2) / 2, y + h * 1.1, text,
            ha="center", va="bottom", color=color, fontsize=9)


def style_axes(ax, grid_axis="y"):
    """Apply spine / grid style to a single Axes (useful after seaborn calls)."""
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_linewidth(0.8)
    ax.spines["bottom"].set_linewidth(0.8)
    ax.spines["left"].set_color("#AAAAAA")
    ax.spines["bottom"].set_color("#AAAAAA")
    ax.grid(True, axis=grid_axis, color="#E5E5E5", linewidth=0.6)
    ax.set_axisbelow(True)
