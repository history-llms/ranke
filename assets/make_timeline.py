"""Draw the README hero figure: what each Ranke checkpoint has (and has not) read.

Run: uv run --with matplotlib python assets/make_timeline.py
Writes assets/ranke-timeline.png (light) and assets/ranke-timeline-dark.png (dark).
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import to_rgba

OUT = Path(__file__).resolve().parent
CUTOFFS = [1900, 1913, 1929]
EVENTS = [(1914, "1914\nFirst World War"), (1933, "1933\nNazis take power")]
X0, X1 = 1860, 1945


def draw(dark: bool, path: Path) -> None:
    ink = "#f2efe6" if dark else "#1c1a16"
    faded = "#9a958a" if dark else "#6f6a5e"
    accent = "#e0707e" if dark else "#8c2332"
    blind = "#3a3732" if dark else "#e9e5da"

    plt.rcParams["font.family"] = ["Segoe UI", "Arial", "DejaVu Sans"]
    fig, ax = plt.subplots(figsize=(12, 4.3), dpi=200)
    fig.patch.set_alpha(0)
    ax.set_facecolor("none")

    rows = list(range(len(CUTOFFS)))[::-1]
    h = 0.52
    for y, cut in zip(rows, CUTOFFS):
        # bar that fades in from the left: texts published up to the cutoff
        n = 400
        xs = np.linspace(X0, cut + 1, n)
        base = np.array(to_rgba(ink))
        for i in range(n - 1):
            a = min(1.0, (xs[i] - X0) / 22) * 0.92
            ax.fill_between([xs[i], xs[i + 1]], y - h / 2, y + h / 2, color=(*base[:3], a), linewidth=0)
        # the years the model has never seen
        ax.fill_between([cut + 1, X1], y - h / 2, y + h / 2, color=blind, linewidth=0)
        ax.text(cut + 1.6, y, "never seen", va="center", ha="left", fontsize=14, color=faded, style="italic")
        ax.text(X0 - 1.5, y, f"Ranke-{cut}", va="center", ha="right", fontsize=17, color=ink, weight="bold")
        ax.plot([cut + 1, cut + 1], [y - h / 2 - 0.06, y + h / 2 + 0.06], color=accent, lw=2.2, solid_capstyle="butt")
        ax.text(cut + 0.6, y + h / 2 + 0.08, f"texts up to {cut}", va="bottom", ha="right", fontsize=13, color=faded)

    for yr, label in EVENTS:
        ax.axvline(yr + 0.5, color=accent, lw=1.1, ls=(0, (3, 3)), zorder=0)
        ax.text(yr + 1.0, len(CUTOFFS) - 0.42, label, fontsize=14, color=accent, va="bottom", ha="left", linespacing=1.15)

    ax.set_xlim(X0 - 19, X1)
    ax.set_ylim(-0.6, len(CUTOFFS) + 0.25)
    ax.set_yticks([])
    ticks = list(range(1870, 1950, 10))
    ax.set_xticks([t for t in ticks if t >= X0])
    ax.tick_params(axis="x", colors=faded, labelsize=13, length=0, pad=6)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(faded)
    ax.spines["bottom"].set_bounds(X0, X1)
    ax.set_xlabel("Publication year of the training texts", color=faded, fontsize=13, labelpad=6)
    ax.annotate("earlier texts", xy=(X0, -0.5), xytext=(X0 + 9, -0.5), fontsize=12.5, color=faded,
                style="italic", va="center", ha="left",
                arrowprops=dict(arrowstyle="-|>", color=faded, lw=0.9, shrinkA=0, shrinkB=0))
    fig.tight_layout()
    fig.savefig(path, transparent=True)
    plt.close(fig)


draw(False, OUT / "ranke-timeline.png")
draw(True, OUT / "ranke-timeline-dark.png")
print("wrote", OUT / "ranke-timeline.png", OUT / "ranke-timeline-dark.png")
