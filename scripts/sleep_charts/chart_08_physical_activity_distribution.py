# %% Run this cell in VS Code to preview the chart with Jupyter.
import sys
from pathlib import Path

import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[2] if "__file__" in globals() else Path.cwd()
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.sleep_charts.common import (
    BG,
    CORAL,
    GRID,
    PURPLE,
    TEAL,
    WHITE,
    base_figure,
    clean_axis,
    pct,
    save_and_preview,
)


def build_chart():
    data = {
        "剧烈活动": ([27, 5, 6, 5, 5, 2, 3, 0], CORAL),
        "中等强度活动": ([24, 8, 6, 1, 5, 4, 3, 2], PURPLE),
        "步行": ([6, 3, 7, 6, 11, 3, 1, 16], TEAL),
    }
    fig = base_figure((12, 8.8), "运动缺口集中在剧烈与中等强度活动", "过去7天内每种活动的天数分布；三个面板使用相同纵轴")
    axes = fig.subplots(1, 3, gridspec_kw={"left": 0.07, "right": 0.96, "top": 0.79, "bottom": 0.16, "wspace": 0.20})
    for ax, (name, (counts, color)) in zip(axes, data.items()):
        percentages = pct(counts)
        x = np.arange(8)
        clean_axis(ax, "y")
        ax.vlines(x, 0, percentages, color=GRID, linewidth=3)
        ax.scatter(x, percentages, s=130, color=color, edgecolor=BG, linewidth=1.4, zorder=3)
        for xi, percentage in zip(x, percentages):
            if percentage >= 9:
                ax.text(xi, percentage + 2.2, f"{percentage:.1f}%", ha="center", fontsize=8.5, color=WHITE)
        ax.set_title(name, color=WHITE, fontsize=14, pad=13)
        ax.set_xticks(x)
        ax.set_xticklabels([str(i) for i in x])
        ax.set_ylim(0, 58)
        ax.set_xlabel("天数", fontsize=10)
    axes[0].set_ylabel("受访者比例", fontsize=10)
    axes[1].set_yticklabels([])
    axes[2].set_yticklabels([])
    return fig


def render(preview: bool = True):
    return save_and_preview(build_chart(), "08_physical_activity_distribution.png", preview)


if __name__ == "__main__":
    print(render(preview=True))

# %%
