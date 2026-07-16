# %% Run this cell in VS Code to preview the chart with Jupyter.
import sys
from pathlib import Path

import numpy as np
from matplotlib.patches import Patch

PROJECT_ROOT = Path(__file__).resolve().parents[2] if "__file__" in globals() else Path.cwd()
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.story_charts.common import (
    AMBER,
    BEDTIME_COLORS,
    BG,
    BLUE,
    CORAL,
    DURATION_COLORS,
    GRID,
    INK,
    MUTED,
    N,
    PANEL_2,
    QUALITY_COLORS,
    add_panel,
    save_and_preview,
    story_figure,
)


def build_chart():
    fig = story_figure(
        (18, 10),
        "一张图看见：睡得晚、睡得短，也睡得不够好",
        "三组图来自同一批受访者的三道独立问题；上床时间不等同实际入睡，也不表示个体流向。",
        "01",
    )

    panels = [(0.035, 0.12, 0.405, 0.70), (0.465, 0.12, 0.245, 0.70), (0.735, 0.12, 0.23, 0.70)]
    for bounds in panels:
        add_panel(fig, bounds)

    fig.text(0.060, 0.785, "01  什么时候睡？", fontsize=13, color=AMBER, fontweight="bold")
    fig.text(0.490, 0.785, "02  睡多久？", fontsize=13, color=BLUE, fontweight="bold")
    fig.text(0.760, 0.785, "03  睡得好吗？", fontsize=13, color=CORAL, fontweight="bold")

    bedtime_counts = np.array([1, 1, 3, 12, 17, 19])
    bedtime_pct = bedtime_counts / N * 100
    bedtime_labels = ["21点前", "21–22点", "22–23点", "23–24点", "0–1点", "1点后"]
    bedtime_colors = BEDTIME_COLORS
    ax_rose = fig.add_axes([0.075, 0.19, 0.325, 0.53], projection="polar")
    ax_rose.set_facecolor("none")
    ax_rose.set_theta_offset(np.pi / 2)
    ax_rose.set_theta_direction(-1)
    theta = np.linspace(0, 2 * np.pi, len(bedtime_counts), endpoint=False)
    inner = 9
    bars = ax_rose.bar(
        theta,
        bedtime_pct,
        width=0.82,
        bottom=inner,
        color=bedtime_colors,
        edgecolor=BG,
        linewidth=2,
    )
    ax_rose.set_ylim(0, 50)
    ax_rose.set_xticks(theta)
    ax_rose.set_xticklabels(bedtime_labels, fontsize=9.2, color=MUTED)
    ax_rose.set_yticks([10, 20, 30, 40])
    ax_rose.set_yticklabels([])
    ax_rose.grid(color=GRID, alpha=0.65)
    ax_rose.spines["polar"].set_visible(False)
    for bar, percentage in zip(bars, bedtime_pct):
        angle = bar.get_x() + bar.get_width() / 2
        ax_rose.text(angle, inner + bar.get_height() + 2.0, f"{percentage:.1f}%", ha="center", va="center", fontsize=8.5)
    ax_rose.text(0, 0.4, "67.9%\n午夜后", ha="center", va="center", color=AMBER, fontsize=17, fontweight="bold")

    duration = [
        ("≥7小时", 21, DURATION_COLORS[0]),
        ("6–6.9小时", 21, DURATION_COLORS[1]),
        ("5–5.9小时", 8, DURATION_COLORS[2]),
        ("<5小时", 3, DURATION_COLORS[3]),
    ]
    dot_colors = [color for _, count, color in duration for _ in range(count)]
    ax_dots = fig.add_axes([0.495, 0.36, 0.185, 0.30])
    ax_dots.set_facecolor("none")
    columns = 9
    for index, color in enumerate(dot_colors):
        x = index % columns
        y = 5 - index // columns
        ax_dots.scatter(x, y, s=225, color=color, edgecolor=PANEL_2, linewidth=1.1)
    ax_dots.set_xlim(-0.7, columns - 0.3)
    ax_dots.set_ylim(-0.7, 5.7)
    ax_dots.axis("off")
    fig.text(0.585, 0.690, "60.4%", ha="center", color=AMBER, fontsize=29, fontweight="bold")
    fig.text(0.585, 0.650, "32 / 53 人睡眠不足7小时", ha="center", color=INK, fontsize=10.5)
    legend_handles = [Patch(facecolor=color, label=f"{label}  {count}人") for label, count, color in duration]
    fig.legend(
        handles=legend_handles,
        loc="lower center",
        bbox_to_anchor=(0.586, 0.185),
        ncol=2,
        frameon=False,
        fontsize=8.8,
        labelcolor=INK,
        handlelength=1.0,
        columnspacing=1.3,
    )

    quality_counts = np.array([7, 25, 14, 7])
    quality_labels = ["非常好", "尚好", "较差", "非常差"]
    quality_colors = QUALITY_COLORS
    ax_donut = fig.add_axes([0.765, 0.32, 0.17, 0.37])
    ax_donut.set_facecolor("none")
    wedges, _ = ax_donut.pie(
        quality_counts,
        startangle=90,
        counterclock=False,
        colors=quality_colors,
        wedgeprops={"width": 0.32, "edgecolor": BG, "linewidth": 2},
    )
    ax_donut.text(0, 0.08, "39.6%", ha="center", va="center", color=CORAL, fontsize=23, fontweight="bold")
    ax_donut.text(0, -0.17, "评价较差", ha="center", va="center", color=MUTED, fontsize=10)
    ax_donut.axis("equal")
    quality_pct = quality_counts / N * 100
    quality_handles = [
        Patch(facecolor=color, label=f"{label}  {percentage:.1f}%")
        for label, percentage, color in zip(quality_labels, quality_pct, quality_colors)
    ]
    fig.legend(
        handles=quality_handles,
        loc="lower center",
        bbox_to_anchor=(0.850, 0.185),
        ncol=2,
        frameon=False,
        fontsize=8.8,
        labelcolor=INK,
        handlelength=1.0,
        columnspacing=1.2,
    )

    fig.text(
        0.50,
        0.060,
        "样本：n=53｜女性71.7%｜21–23岁75.5%｜三年级77.4%｜艺术类49.1%",
        ha="center",
        color=MUTED,
        fontsize=10,
    )
    return fig


def render(preview: bool = True):
    return save_and_preview(build_chart(), "01_sleep_three_layer_profile.png", preview)


if __name__ == "__main__":
    print(render(preview=True))
