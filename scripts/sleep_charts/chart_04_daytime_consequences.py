# %% Run this cell in VS Code to preview the chart with Jupyter.
import sys
from pathlib import Path

import matplotlib as mpl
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
    LAVENDER,
    N,
    ON_DARK,
    PURPLE,
    SOFT,
    base_figure,
    clean_axis,
    pct,
    save_and_preview,
)


def build_chart():
    rows = {
        "日间困倦 / 精力不足": [12, 13, 14, 14],
        "学习或工作效率下降": [12, 12, 18, 11],
        "因睡眠问题需要补觉": [17, 5, 14, 17],
    }
    labels = ["从未", "每周不足1次", "每周1–2次", "每周3次及以上"]
    colors = [SOFT, LAVENDER, BLUE, PURPLE]

    fig = base_figure((12, 7.4), "睡眠问题没有停在夜晚，而是延伸到了白天", "三项后果均有超过一半的受访者每周至少发生1次")
    ax = fig.add_axes([0.18, 0.20, 0.72, 0.58])
    clean_axis(ax)
    y = np.arange(len(rows))[::-1]
    for yi, (name, counts) in zip(y, rows.items()):
        percentages = pct(counts)
        left = 0
        for index, (percentage, color) in enumerate(zip(percentages, colors)):
            ax.barh(yi, percentage, left=left, height=0.46, color=color, edgecolor=BG, linewidth=1.4)
            if percentage >= 9:
                label_color = ON_DARK if index >= 2 else INK
                ax.text(left + percentage / 2, yi, f"{percentage:.1f}%", ha="center", va="center", fontsize=9, fontweight="bold", color=label_color)
            left += percentage
        weekly = (counts[2] + counts[3]) / N * 100
        ax.text(103, yi, f"每周≥1次  {weekly:.1f}%", va="center", fontsize=10, color=AMBER, fontweight="bold")
    ax.set_yticks(y)
    ax.set_yticklabels(rows.keys(), fontsize=11.5, color=INK)
    ax.set_xlim(0, 124)
    ax.set_xticks([0, 25, 50, 75, 100])
    ax.set_xticklabels(["0%", "25%", "50%", "75%", "100%"])
    ax.grid(axis="x", color=GRID, alpha=0.55)
    handles = [mpl.patches.Patch(color=color, label=label) for color, label in zip(colors, labels)]
    fig.legend(handles=handles, loc="lower center", ncol=4, frameon=False, bbox_to_anchor=(0.5, 0.08), labelcolor=INK)
    return fig


def render(preview: bool = True):
    return save_and_preview(build_chart(), "04_daytime_consequences.png", preview)


if __name__ == "__main__":
    print(render(preview=True))

# %%
