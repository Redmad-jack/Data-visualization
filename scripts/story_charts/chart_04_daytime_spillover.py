# %% Run this cell in VS Code to preview the chart with Jupyter.
import sys
from pathlib import Path

import numpy as np
from matplotlib.lines import Line2D

PROJECT_ROOT = Path(__file__).resolve().parents[2] if "__file__" in globals() else Path.cwd()
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.story_charts.common import (
    BG,
    DAYTIME_COLORS,
    DAYTIME_INTENSITY_COLOR,
    DAYTIME_REACH_COLOR,
    GRID,
    INK,
    MUTED,
    N,
    add_panel,
    best_text_color,
    clean_axis,
    save_and_preview,
    story_figure,
)


def build_chart():
    labels = ["日间困倦／精力不足", "学习或工作效率下降", "因睡眠问题补觉"]
    response_labels = ["从未", "每周不足 1 次", "每周 1–2 次", "每周 3 次及以上"]
    counts = np.array(
        [
            [12, 13, 14, 14],
            [12, 12, 18, 11],
            [17, 5, 14, 17],
        ]
    )
    shares = counts / N * 100
    weekly_reach = counts[:, 2:].sum(axis=1) / N * 100
    weights = np.arange(4)
    intensity = counts @ weights / (3 * N) * 100

    fig = story_figure(
        (16, 10),
        "睡不好并不止发生在夜里：三类白天表现均有约半数学生每周自报出现",
        "左侧保留完整频率结构，右侧用两个指标比较影响的覆盖面与频繁程度；结果均为受访者自报，不代表因果关系。",
        "04",
    )
    add_panel(fig, (0.025, 0.075, 0.585, 0.72))
    add_panel(fig, (0.635, 0.075, 0.34, 0.72))

    ax_stack = fig.add_axes([0.075, 0.205, 0.49, 0.47])
    ax_stack.set_facecolor("none")
    colors = DAYTIME_COLORS
    y = np.arange(len(labels))
    left = np.zeros(len(labels))
    for column, (name, color) in enumerate(zip(response_labels, colors)):
        values = shares[:, column]
        bars = ax_stack.barh(
            y,
            values,
            left=left,
            height=0.52,
            color=color,
            edgecolor=BG,
            linewidth=1.2,
            label=name,
        )
        for bar, value in zip(bars, values):
            if value >= 8:
                ax_stack.text(
                    bar.get_x() + bar.get_width() / 2,
                    bar.get_y() + bar.get_height() / 2,
                    f"{value:.1f}%",
                    ha="center",
                    va="center",
                    color=best_text_color(color),
                    fontsize=9.2,
                    fontweight="bold",
                )
        left += values
    clean_axis(ax_stack, "x")
    ax_stack.set_xlim(0, 100)
    ax_stack.set_xticks(np.arange(0, 101, 20))
    ax_stack.set_xticklabels([f"{value}%" for value in range(0, 101, 20)], color=MUTED)
    ax_stack.set_yticks(y)
    ax_stack.set_yticklabels(labels, color=INK, fontsize=12)
    ax_stack.invert_yaxis()
    ax_stack.set_title("每种影响出现得多频繁？", loc="left", color=INK, fontsize=14, fontweight="bold", pad=20)
    ax_stack.legend(
        loc="lower left",
        bbox_to_anchor=(-0.01, -0.31),
        ncol=2,
        frameon=False,
        labelcolor=INK,
        fontsize=9.5,
        handlelength=1.5,
    )

    ax_metric = fig.add_axes([0.69, 0.205, 0.23, 0.47])
    ax_metric.set_facecolor("none")
    clean_axis(ax_metric, "x")
    ax_metric.set_xlim(0, 70)
    ax_metric.set_ylim(len(labels) - 0.55, -0.55)
    ax_metric.set_xticks(np.arange(0, 71, 10))
    ax_metric.set_xticklabels([f"{value}" for value in range(0, 71, 10)], color=MUTED, fontsize=8.5)
    ax_metric.set_yticks(y)
    ax_metric.set_yticklabels(["困倦", "效率下降", "补觉"], color=INK, fontsize=11)
    for yi, reach, score in zip(y, weekly_reach, intensity):
        ax_metric.plot([score, reach], [yi, yi], color=GRID, linewidth=5, solid_capstyle="round", zorder=1)
        ax_metric.scatter(score, yi, s=120, color=DAYTIME_INTENSITY_COLOR, edgecolor=BG, linewidth=1.4, zorder=3)
        ax_metric.scatter(reach, yi, s=120, color=DAYTIME_REACH_COLOR, edgecolor=BG, linewidth=1.4, zorder=3)
        ax_metric.text(score, yi - 0.20, f"{score:.1f}分", ha="center", color=DAYTIME_INTENSITY_COLOR, fontsize=9, fontweight="bold")
        ax_metric.text(reach, yi + 0.27, f"{reach:.1f}%", ha="center", color=DAYTIME_REACH_COLOR, fontsize=9.3, fontweight="bold")
    ax_metric.set_title("覆盖率与频率分（共用 0–100 标尺）", loc="left", color=INK, fontsize=13, fontweight="bold", pad=20)

    handles = [
        Line2D([0], [0], marker="o", color="none", markerfacecolor=DAYTIME_REACH_COLOR, markeredgecolor=INK, markersize=9, label="每周至少 1 次"),
        Line2D([0], [0], marker="o", color="none", markerfacecolor=DAYTIME_INTENSITY_COLOR, markeredgecolor=INK, markersize=9, label="标准化频率分（非比例）"),
    ]
    ax_metric.legend(
        handles=handles,
        loc="lower left",
        bbox_to_anchor=(-0.02, -0.30),
        frameon=False,
        labelcolor=INK,
        fontsize=9.5,
    )

    fig.text(
        0.69,
        0.125,
        "标准化频率分 = 按 0／1／2／3 加权后的得分，\n再换算为 0–100；它不是百分比，也不是医学量表。",
        color=MUTED,
        fontsize=9.3,
        linespacing=1.55,
    )
    return fig


def render(preview: bool = True):
    return save_and_preview(build_chart(), "04_daytime_spillover.png", preview)


if __name__ == "__main__":
    print(render(preview=True))
