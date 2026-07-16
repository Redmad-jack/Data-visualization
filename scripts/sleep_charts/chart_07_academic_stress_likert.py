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
    CORAL,
    INK,
    LAVENDER,
    ON_DARK,
    PURPLE,
    SOFT,
    base_figure,
    clean_axis,
    pct,
    save_and_preview,
)


def build_chart():
    labels = ["完全没有", "较轻", "中等", "较大", "极大"]
    values = pct([1, 10, 14, 23, 5])
    colors = [SOFT, LAVENDER, BLUE, PURPLE, CORAL]
    starts = np.array([-(values[0] + values[1] + values[2] / 2), -(values[1] + values[2] / 2), -values[2] / 2, values[2] / 2, values[2] / 2 + values[3]])

    fig = base_figure((11, 6.4), "超过一半受访者承受较大或极大学业压力", "中等压力置于中心；低压力向左，高压力向右")
    ax = fig.add_axes([0.10, 0.26, 0.80, 0.42])
    clean_axis(ax)
    for index, (start, value, color, label) in enumerate(zip(starts, values, colors, labels)):
        ax.barh([0], [value], left=start, height=0.48, color=color, edgecolor=BG, linewidth=1.3)
        if value >= 7:
            label_color = INK if index < 2 else ON_DARK
            ax.text(start + value / 2, 0, f"{label}\n{value:.1f}%", ha="center", va="center", fontsize=9.5, fontweight="bold", color=label_color)
    ax.axvline(0, color=INK, linewidth=1, alpha=0.8)
    ax.set_xlim(-48, 64)
    ax.set_ylim(-0.8, 0.8)
    ax.set_yticks([])
    ax.set_xticks([-40, -20, 0, 20, 40, 60])
    ax.set_xticklabels(["40%", "20%", "0", "20%", "40%", "60%"])
    fig.text(0.72, 0.69, "52.8%  较大 / 极大", ha="center", color=AMBER, fontsize=15, fontweight="bold")
    return fig


def render(preview: bool = True):
    return save_and_preview(build_chart(), "07_academic_stress_likert.png", preview)


if __name__ == "__main__":
    print(render(preview=True))

# %%
