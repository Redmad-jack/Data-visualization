# %% Run this cell in VS Code to preview the chart with Jupyter.
import sys
from pathlib import Path

import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[2] if "__file__" in globals() else Path.cwd()
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.sleep_charts.common import (
    AMBER,
    BG,
    BLUE,
    GRID,
    INK,
    N,
    PURPLE,
    TEAL,
    base_figure,
    save_and_preview,
)


def build_chart():
    labels = ["21:00前", "21:00–21:59", "22:00–22:59", "23:00–23:59", "00:00–00:59", "01:00及以后"]
    counts = np.array([1, 1, 3, 12, 17, 19])
    percentages = counts / N * 100
    colors = ["#C6CDF0", "#AEBBEA", BLUE, "#7885DE", PURPLE, AMBER]

    fig = base_figure((10, 9), "近七成受访者在午夜后上床", "上床时间越晚，柱形越向外延伸；午夜后的两档用高亮色标出")
    ax = fig.add_axes([0.14, 0.11, 0.72, 0.72], projection="polar")
    ax.set_theta_offset(np.pi / 2)
    ax.set_theta_direction(-1)
    theta = np.linspace(0, 2 * np.pi, len(counts), endpoint=False)
    inner_radius = 10
    bars = ax.bar(
        theta,
        percentages,
        width=0.82,
        bottom=inner_radius,
        color=colors,
        alpha=0.95,
        edgecolor=BG,
        linewidth=2,
    )
    ax.set_ylim(0, 50)
    ax.set_xticks(theta)
    ax.set_xticklabels(labels, fontsize=10.5, color=INK)
    ax.set_yticks([10, 20, 30, 40])
    ax.set_yticklabels([])
    ax.grid(color=GRID, alpha=0.8)
    ax.spines["polar"].set_visible(False)
    for bar, percentage in zip(bars, percentages):
        angle = bar.get_x() + bar.get_width() / 2
        ax.text(
            angle,
            bar.get_height() + inner_radius + 2.3,
            f"{percentage:.1f}%",
            ha="center",
            va="center",
            fontsize=10,
            fontweight="bold",
        )
    ax.text(0, 0.6, "67.9%\n午夜后", ha="center", va="center", fontsize=19, fontweight="bold", color=AMBER)
    return fig


def render(preview: bool = True):
    return save_and_preview(build_chart(), "01_bedtime_rose.png", preview)


if __name__ == "__main__":
    print(render(preview=True))

# %%
