"""
tidygraph_showcase.py
=====================
Reproduces the 3 × 5 gallery of chart types from the tidygraph / ggplot2
reference image, using the custom Python theme defined in tidygraph_theme.py.

Run:
    python3 tidygraph_showcase.py

Output:
    tidygraph_showcase.png   (high-resolution PNG, ~2900 px wide)
"""

import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.ticker as mticker
from matplotlib.colors import LinearSegmentedColormap
from scipy.ndimage import gaussian_filter1d

import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from tidygraph_theme import (apply_theme, PALETTE, PALETTE_GRADIENT,
                              add_significance_bracket, style_axes)

apply_theme()
rng = np.random.default_rng(42)

# ── colour shortcuts ──────────────────────────────────────────────────────────
BLUE     = PALETTE[0]   # #4E79A7
ORANGE   = PALETTE[1]   # #F28E2B
YELLOW   = PALETTE[2]   # #E6C229
TEAL     = PALETTE[3]   # #76B7B2
BLUE_L   = "#A8C8E8"
ORANGE_L = "#FAD0A0"
YELLOW_L = "#F5E6A0"
TEAL_L   = "#B8DDD9"

colors_stack = [BLUE, TEAL, YELLOW, ORANGE]
treatments   = ["A", "B", "C", "D"]

# ── figure layout ─────────────────────────────────────────────────────────────
fig = plt.figure(figsize=(20, 12))
gs  = fig.add_gridspec(3, 5, hspace=0.60, wspace=0.40,
                        left=0.05, right=0.98, top=0.96, bottom=0.07)
axes = [[fig.add_subplot(gs[r, c]) for c in range(5)] for r in range(3)]


# ─────────────────────────────────────────────────────────────────────────────
# ROW 0
# ─────────────────────────────────────────────────────────────────────────────

# [0,0] Scatter with reference lines
ax = axes[0][0]
area = rng.exponential(80_000, 20)
pop  = rng.exponential(10, 20)
pop[2]  = 82;  area[2]  = 420_000
pop[3]  = 65;  area[3]  = 350_000
pop[4]  = 38;  area[4]  = 280_000
ax.scatter(area, pop, color=BLUE, s=40, zorder=3)
ax.axhline(30,  color="#555555", linewidth=0.8, linestyle="--")
ax.axvline(3e5, color="#555555", linewidth=0.8, linestyle="--")
ax.set_xlabel("area");  ax.set_ylabel("population")
ax.xaxis.set_major_formatter(
    mticker.FuncFormatter(lambda x, _: f"{x/1e5:.0f}e+05" if x > 0 else "0e+00"))
ax.set_xticks([0, 1e5, 2e5, 3e5, 4e5])
ax.set_xticklabels(["0e+00", "1e+05", "2e+05", "3e+05", "4e+05"], fontsize=7)
style_axes(ax)

# [0,1] Proportional stacked bar (energy mix by year)
ax = axes[0][1]
years = np.arange(2007, 2026)
n     = len(years)
e1 = rng.uniform(0.55, 0.70, n)
e2 = rng.uniform(0.10, 0.18, n)
e3 = rng.uniform(0.08, 0.14, n)
e4 = 1 - e1 - e2 - e3
bottom = np.zeros(n)
for vals, col in zip([e1, e2, e3, e4], colors_stack):
    ax.bar(years, vals, bottom=bottom, color=col, width=0.85, linewidth=0)
    bottom += vals
ax.set_xlabel("year");  ax.set_ylabel("energy")
ax.set_ylim(0, 1);  ax.set_xlim(years[0] - 0.5, years[-1] + 0.5)
ax.yaxis.set_major_formatter(mticker.FormatStrFormatter("%.2f"))
ax.set_xticks([2010, 2015, 2020, 2025])
style_axes(ax, grid_axis="y")

# [0,2] Lollipop / dot plot with value labels
ax = axes[0][2]
means_lol  = [4.2, 12.0, 38.4, 22.8]
dot_colors = [BLUE, BLUE, YELLOW, ORANGE]
for i, (t, m, c) in enumerate(zip(treatments, means_lol, dot_colors)):
    ax.plot([t, t], [0, m], color=c, linewidth=1.2, zorder=2)
    ax.scatter([t], [m], color=c, s=90, zorder=3)
    ax.text(i, m + 1.5, str(m), ha="center", va="bottom", fontsize=8, color=c)
ax.set_xlabel("treatment");  ax.set_ylabel("score")
ax.set_ylim(0, 45)
style_axes(ax)

# [0,3] Box plot
ax = axes[0][3]
box_data = [
    rng.exponential(2, 30) + 2,
    np.concatenate([rng.normal(12, 3, 25), [22, 24]]),
    rng.normal(30, 8, 30),
    rng.normal(22, 4, 30),
]
bp = ax.boxplot(box_data, patch_artist=True, widths=0.5,
                medianprops=dict(color="white", linewidth=1.5),
                whiskerprops=dict(linewidth=0.8),
                capprops=dict(linewidth=0.8),
                flierprops=dict(marker="o", markersize=4))
box_face  = [BLUE_L, BLUE_L, YELLOW_L, ORANGE_L]
box_edge  = [BLUE,   BLUE,   YELLOW,   ORANGE]
for patch, fc, ec in zip(bp["boxes"], box_face, box_edge):
    patch.set_facecolor(fc); patch.set_edgecolor(ec); patch.set_linewidth(0.8)
for flier, ec in zip(bp["fliers"], box_edge):
    flier.set_markerfacecolor(ec); flier.set_markeredgecolor(ec)
ax.set_xticklabels(treatments)
ax.set_xlabel("treatment");  ax.set_ylabel("score")
style_axes(ax)

# [0,4] Bar + error bars + significance brackets
ax = axes[0][4]
x_pos = np.array([0, 1])
width = 0.35
bar_data = {
    "blue":   {"means": [5, 35],  "errs": [1.5, 3.0],  "color": BLUE_L,   "ec": BLUE},
    "orange": {"means": [12, 22], "errs": [4.0, 2.5],  "color": ORANGE_L, "ec": ORANGE},
}
for gi, (_, bd) in enumerate(bar_data.items()):
    offset = (gi - 0.5) * width
    ax.bar(x_pos + offset, bd["means"], width=width * 0.9,
           color=bd["color"], edgecolor=bd["ec"], linewidth=0.8,
           yerr=bd["errs"],
           error_kw=dict(elinewidth=0.8, capsize=3, ecolor=bd["ec"]))
    for xi, (m, e) in enumerate(zip(bd["means"], bd["errs"])):
        jx = rng.normal(x_pos[xi] + offset, 0.04, 4)
        jy = rng.normal(m, e * 0.5, 4)
        ax.scatter(jx, jy, color=bd["ec"], s=20, zorder=4)
add_significance_bracket(ax, -0.18, 0.18, 16, 1.5, "**")
add_significance_bracket(ax, 0.82,  1.18, 43, 1.5, "*")
ax.set_xticks(x_pos);  ax.set_xticklabels(["placebo", "treatment"])
ax.set_ylabel("score")
style_axes(ax)


# ─────────────────────────────────────────────────────────────────────────────
# ROW 1
# ─────────────────────────────────────────────────────────────────────────────

# [1,0] Line + confidence band (2 series)
ax = axes[1][0]
days = np.linspace(0, 30, 300)
def sigmoid_smooth(x, L, k, x0):
    return L / (1 + np.exp(-k * (x - x0)))

m1 = gaussian_filter1d(sigmoid_smooth(days, 2.9, 0.35, 10) +
                        rng.normal(0, 0.04, len(days)), 6)
m2 = gaussian_filter1d(sigmoid_smooth(days, 2.4, 0.40,  8) +
                        rng.normal(0, 0.04, len(days)), 6)
s1 = gaussian_filter1d(np.abs(rng.normal(0.12, 0.03, len(days))), 10)
s2 = gaussian_filter1d(np.abs(rng.normal(0.10, 0.03, len(days))), 10)
ax.fill_between(days, m1 - s1, m1 + s1, color=ORANGE, alpha=0.25)
ax.fill_between(days, m2 - s2, m2 + s2, color=BLUE,   alpha=0.25)
ax.plot(days, m1, color=ORANGE, linewidth=1.8)
ax.plot(days, m2, color=BLUE,   linewidth=1.8)
ax.set_xlabel("day");  ax.set_ylabel("score")
ax.set_xlim(0, 30);    ax.set_ylim(0, 3.2)
style_axes(ax)

# [1,1] Multi-series area / ribbon time series
ax = axes[1][1]
t = np.linspace(0, 10, 600)
base_wave = np.sin(t * 2 * np.pi / 1.5) * 0.5 + 0.5
n_series  = 8
grad_cols = PALETTE_GRADIENT[:n_series]
for i, col in enumerate(grad_cols):
    offset = i * 6500
    amp    = 32000 - i * 2500
    wave   = (base_wave * amp + offset +
              rng.normal(0, 600, len(t)))
    ax.fill_between(t, offset, wave, color=col, alpha=0.55, linewidth=0)
    ax.plot(t, wave, color=col, linewidth=0.5)
date_ticks  = np.linspace(0, 10, 5)
date_labels = ["Sep 04", "Sep 05", "Sep 07", "Sep 09", "Sep 10"]
ax.set_xticks(date_ticks);  ax.set_xticklabels(date_labels, fontsize=7.5)
ax.set_xlabel("date");  ax.set_ylabel("power")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{int(x):,}"))
style_axes(ax)

# [1,2] Violin plot
ax = axes[1][2]
vdata = [
    rng.normal(2,  0.3, 80),
    rng.normal(5,  1.0, 80),
    rng.normal(35, 8,   80),
    rng.normal(22, 2.5, 80),
]
vcolors = [BLUE, BLUE_L, YELLOW, ORANGE]
for i, (vd, vc) in enumerate(zip(vdata, vcolors)):
    parts = ax.violinplot([vd], positions=[i], widths=0.65,
                          showmeans=False, showmedians=False, showextrema=False)
    for pc in parts["bodies"]:
        pc.set_facecolor(vc); pc.set_edgecolor(vc); pc.set_alpha(0.85)
    jx = rng.normal(i, 0.04, len(vd))
    ax.scatter(jx, vd, color=vc, s=7, alpha=0.55, zorder=3,
               edgecolors="white", linewidths=0.3)
ax.set_xticks(range(4));  ax.set_xticklabels(treatments)
ax.set_xlabel("treatment");  ax.set_ylabel("score")
style_axes(ax)

# [1,3] Donut chart
ax = axes[1][3]
donut_vals = [0.35, 0.25, 0.20, 0.12, 0.08]
donut_cols = [BLUE, TEAL, YELLOW, ORANGE, BLUE_L]
ax.pie(donut_vals, colors=donut_cols,
       startangle=90, counterclock=False,
       wedgeprops=dict(width=0.5, edgecolor="white", linewidth=1.5))
ax.set_title("energy", pad=4)
ax.axis("equal");  ax.grid(False)

# [1,4] Spaghetti lines
ax = axes[1][4]
months = np.arange(1, 13)
for _ in range(30):
    temps = gaussian_filter1d(rng.normal(0, 1, 12).cumsum() + 5, 1)
    ax.plot(months, temps, color=BLUE, linewidth=0.5, alpha=0.35)
mean_temp = gaussian_filter1d(
    np.array([2, 3, 5, 8, 13, 18, 22, 22, 17, 12, 7, 3], dtype=float), 1)
ax.plot(months, mean_temp, color=BLUE, linewidth=2.2)
ax.set_xticks(months)
ax.set_xticklabels([f"{m:02d}" for m in months], fontsize=7.5)
ax.set_xlabel("month");  ax.set_ylabel("max_temperature")
style_axes(ax)


# ─────────────────────────────────────────────────────────────────────────────
# ROW 2
# ─────────────────────────────────────────────────────────────────────────────

# [2,0] Horizontal dot / strip plot
ax = axes[2][0]
strip_data  = [rng.normal(5,  0.8, 40),
               rng.normal(15, 3.0, 40),
               rng.normal(28, 5.0, 40),
               rng.normal(35, 3.0, 40)]
strip_cols  = [BLUE, BLUE_L, YELLOW, ORANGE]
strip_fcols = [BLUE_L, BLUE_L, YELLOW_L, ORANGE_L]
for i, (sd, sc, sfc) in enumerate(zip(strip_data, strip_cols, strip_fcols)):
    span = np.ptp(sd)
    ax.barh(i, span * 1.8, left=sd.min() - span * 0.4,
            height=0.55, color=sfc, alpha=0.65, zorder=1)
    jy = rng.normal(i, 0.06, len(sd))
    ax.scatter(sd, jy, color=sc, s=18, alpha=0.85, zorder=3,
               edgecolors="white", linewidths=0.3)
    ax.scatter([np.median(sd)], [i], color=sc, s=60, zorder=4,
               edgecolors="white", linewidths=0.8)
ax.set_yticks(range(4));  ax.set_yticklabels(treatments)
ax.set_xlabel("score");   ax.set_ylabel("treatment")
style_axes(ax, grid_axis="x")
ax.grid(True, axis="x", color="#E5E5E5", linewidth=0.6)
ax.grid(False, axis="y")

# [2,1] Heatmap (year × month)
ax = axes[2][1]
heat_years  = np.arange(1900, 2010)
heat_months = np.arange(1, 13)
Z = rng.uniform(0, 1, (len(heat_years), len(heat_months)))
for i in range(len(heat_years)):
    Z[i] += np.sin(np.linspace(0, np.pi, 12)) * 0.3
Z = np.clip(Z, 0, 1)
cmap_heat = LinearSegmentedColormap.from_list(
    "tidy_heat", ["#1B0A4F", "#2E4FA3", "#3B9AB2", "#78C679", "#FED976", "#FEB24C"])
ax.imshow(Z, aspect="auto", cmap=cmap_heat, origin="upper",
          extent=[0.5, 12.5, heat_years[-1] + 0.5, heat_years[0] - 0.5])
ax.set_xticks(heat_months)
ax.set_xticklabels([f"{m:02d}" for m in heat_months], fontsize=7.5)
ax.set_xlabel("month");  ax.set_ylabel("year")
ax.grid(False)
ax.spines["top"].set_visible(False);  ax.spines["right"].set_visible(False)

# [2,2] Filled area time series (normalised, multi-series)
ax = axes[2][2]
t2 = np.linspace(0, 10, 600)
grad_cols2 = [BLUE, TEAL, "#59A14F", YELLOW, ORANGE, "#D94F00"]
for i, col in enumerate(grad_cols2):
    wave = (np.sin(t2 * 2 * np.pi / 1.5 + i * 0.5) * 0.25 + 0.55 +
            rng.normal(0, 0.025, len(t2)))
    wave = np.clip(wave, 0, 1)
    ax.fill_between(t2, 0, wave, color=col, alpha=0.45, linewidth=0)
    ax.plot(t2, wave, color=col, linewidth=0.8)
ax.set_xticks(date_ticks);  ax.set_xticklabels(date_labels, fontsize=7.5)
ax.set_xlabel("date");  ax.set_ylabel("power")
ax.set_ylim(0, 1)
style_axes(ax)

# [2,3] Line + error bars (2 series)
ax = axes[2][3]
days2 = np.arange(0, 31, 2)
m_b = gaussian_filter1d(
    sigmoid_smooth(days2.astype(float), 2.8, 0.35, 10) +
    rng.normal(0, 0.08, len(days2)), 2)
m_o = gaussian_filter1d(
    sigmoid_smooth(days2.astype(float), 2.5, 0.40,  8) +
    rng.normal(0, 0.08, len(days2)), 2)
e_b = rng.uniform(0.08, 0.22, len(days2))
e_o = rng.uniform(0.08, 0.22, len(days2))
ax.errorbar(days2, m_b, yerr=e_b, color=BLUE,   fmt="-o", markersize=5,
            linewidth=1.5, capsize=3, capthick=0.8, elinewidth=0.8)
ax.errorbar(days2, m_o, yerr=e_o, color=ORANGE, fmt="-o", markersize=5,
            linewidth=1.5, capsize=3, capthick=0.8, elinewidth=0.8)
ax.set_xlabel("day");  ax.set_ylabel("score")
ax.set_xlim(0, 30);    ax.set_ylim(0, 3.2)
style_axes(ax)

# [2,4] Absolute stacked bar (energy by year)
ax = axes[2][4]
years2 = np.arange(2007, 2026)
n2     = len(years2)
e1b = rng.uniform(200, 280, n2)
e2b = rng.uniform(100, 160, n2)
e3b = rng.uniform( 80, 130, n2)
e4b = rng.uniform( 50,  90, n2)
bottom2 = np.zeros(n2)
for vals, col in zip([e1b, e2b, e3b, e4b], colors_stack):
    ax.bar(years2, vals, bottom=bottom2, color=col, width=0.85, linewidth=0)
    bottom2 += vals
ax.set_xlabel("year");  ax.set_ylabel("energy")
ax.set_xlim(years2[0] - 0.5, years2[-1] + 0.5)
ax.set_xticks([2010, 2015, 2020, 2025])
style_axes(ax, grid_axis="y")


# ─────────────────────────────────────────────────────────────────────────────
# Final polish
# ─────────────────────────────────────────────────────────────────────────────
for row in axes:
    for ax in row:
        ax.tick_params(axis="both", which="both", length=3, pad=3)

plt.savefig("tidygraph_showcase.png", dpi=150, bbox_inches="tight",
            facecolor="white")
print("Saved: tidygraph_showcase.png")
