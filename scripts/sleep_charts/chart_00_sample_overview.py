# %% Run this cell in VS Code to preview the chart with Jupyter.
import sys
from pathlib import Path

import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[2] if "__file__" in globals() else Path.cwd()
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.sleep_charts.common import (
    INK,
    LAVENDER,
    MUTED,
    SAMPLE_COLORS,
    base_figure,
    rounded_panel,
    save_and_preview,
)


def build_chart():
    fig = base_figure((12, 6.8), "样本概览", "先说明我们观察的是谁，再讨论睡眠状况")
    ax = fig.add_axes([0.04, 0.12, 0.92, 0.72])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    rounded_panel(ax, (0.01, 0.05), 0.98, 0.87)

    cards = [
        ("53", "有效样本", SAMPLE_COLORS[0]),
        ("71.7%", "女性", SAMPLE_COLORS[1]),
        ("75.5%", "21–23岁", SAMPLE_COLORS[2]),
        ("77.4%", "三年级", SAMPLE_COLORS[3]),
        ("49.1%", "艺术类", SAMPLE_COLORS[4]),
    ]
    xs = np.linspace(0.11, 0.89, len(cards))
    for x, (value, label, color) in zip(xs, cards):
        value_fontsize = 21 if value == "53" else 15.5
        ax.scatter([x], [0.67], s=3800, color=color, alpha=0.14, edgecolors="none")
        ax.scatter([x], [0.67], s=2600, facecolors="none", edgecolors=color, linewidths=2.2)
        ax.text(x, 0.67, value, ha="center", va="center", fontsize=value_fontsize, fontweight="bold", color=INK)
        ax.text(x, 0.40, label, ha="center", va="center", fontsize=12, color=MUTED)
    ax.text(
        0.5,
        0.18,
        "样本集中于女性、21–23岁与三年级学生，结论仅描述本次受访者。",
        ha="center",
        fontsize=10.5,
        color=LAVENDER,
    )
    return fig


def render(preview: bool = True):
    return save_and_preview(build_chart(), "00_sample_overview.png", preview)


if __name__ == "__main__":
    print(render(preview=True))

# %%
