# tidygraph_python

A Python / matplotlib theme that replicates the **tidygraph / ggplot2** visual
style — clean white background, blue-orange-yellow palette, minimal spines, and
subtle horizontal grid lines.

## Files

| File | Purpose |
|---|---|
| `tidygraph_theme.py` | Core theme, palette constants, and helper functions |
| `tidygraph_showcase.py` | Demo script reproducing all 15 chart types from the reference image |
| `__init__.py` | Package entry-point (re-exports the public API) |

## Quick start

```python
from tidygraph_theme import apply_theme, PALETTE, style_axes

apply_theme()          # call once — sets global rcParams

import matplotlib.pyplot as plt
fig, ax = plt.subplots()
ax.plot([1, 2, 3], [4, 1, 8], color=PALETTE[0])
style_axes(ax)
plt.show()
```

## Public API

### `apply_theme()`
Applies the tidygraph rcParams globally (white background, no top/right spines,
light horizontal grid, blue-first colour cycle, DejaVu Sans font).

### `PALETTE`
A 10-colour discrete list: blue, orange, yellow, teal, green, …

### `PALETTE_GRADIENT`
An 8-colour blue → orange gradient for multi-series ribbon / area charts.

### `get_palette(n, gradient=False)`
Returns *n* colours from `PALETTE` (or `PALETTE_GRADIENT`), cycling if needed.

### `style_axes(ax, grid_axis="y")`
Applies the theme's spine and grid style to a single `Axes` object.  
Useful after seaborn calls that reset spines.

### `add_significance_bracket(ax, x1, x2, y, h, text)`
Draws a significance bracket (e.g. `**`) between two x positions on `ax`.

## Chart types demonstrated

| Row | Col | Chart type |
|-----|-----|------------|
| 0 | 0 | Scatter with reference lines |
| 0 | 1 | Proportional stacked bar |
| 0 | 2 | Lollipop / dot plot with value labels |
| 0 | 3 | Box plot |
| 0 | 4 | Bar + error bars + significance brackets |
| 1 | 0 | Line + confidence band (2 series) |
| 1 | 1 | Multi-series area / ribbon time series |
| 1 | 2 | Violin plot with jitter |
| 1 | 3 | Donut chart |
| 1 | 4 | Spaghetti lines |
| 2 | 0 | Horizontal dot / strip plot |
| 2 | 1 | Heatmap (year × month) |
| 2 | 2 | Filled area time series (normalised) |
| 2 | 3 | Line + error bars (2 series) |
| 2 | 4 | Absolute stacked bar |

## Dependencies

```
matplotlib
numpy
scipy
```

Install with:
```bash
pip install matplotlib numpy scipy
```
