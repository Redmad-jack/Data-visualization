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
    INK,
    MUTED,
    PANEL_2,
    RISK_CATEGORY_COLORS,
    add_panel,
    clean_axis,
    save_and_preview,
    story_figure,
)


def build_chart():
    signals = [
        ("每天睡前1小时使用手机", 69.8, "手机使用", RISK_CATEGORY_COLORS["手机使用"], "37/53"),
        ("午夜后上床", 67.9, "睡眠状态", RISK_CATEGORY_COLORS["睡眠状态"], "36/53"),
        ("每天使用手机至少6小时", 64.2, "手机使用", RISK_CATEGORY_COLORS["手机使用"], "34/53"),
        ("睡眠不足7小时", 60.4, "睡眠状态", RISK_CATEGORY_COLORS["睡眠状态"], "32/53"),
        ("经常或总是因手机推迟睡眠", 56.6, "手机使用", RISK_CATEGORY_COLORS["手机使用"], "30/53"),
        ("较大或极大学业压力", 52.8, "学业压力", RISK_CATEGORY_COLORS["学业压力"], "28/53"),
        ("过去7天无剧烈运动", 50.9, "生活方式", RISK_CATEGORY_COLORS["生活方式"], "27/53"),
        ("睡眠质量较差或非常差", 39.6, "睡眠状态", RISK_CATEGORY_COLORS["睡眠状态"], "21/53"),
    ]

    fig = story_figure(
        (15, 9),
        "八项自报表现中，七项覆盖了至少一半受访者",
        "主排名统一采用 n=53；条形长度只比较不同问题中的普遍程度，不表示因素之间存在因果关系。",
        "02",
    )
    add_panel(fig, (0.035, 0.10, 0.93, 0.72))

    ax = fig.add_axes([0.31, 0.17, 0.61, 0.57])
    ax.set_facecolor("none")
    clean_axis(ax, "x")
    y = np.arange(len(signals))[::-1]
    values = [signal[1] for signal in signals]
    colors = [signal[3] for signal in signals]
    ax.barh(y, [100] * len(signals), color=PANEL_2, height=0.50, edgecolor="none")
    ax.barh(y, values, color=colors, height=0.50, edgecolor="none", alpha=0.96)
    ax.axvline(50, color=AMBER, linestyle=(0, (4, 4)), linewidth=1.3, alpha=0.9)
    ax.text(50, len(signals) - 0.15, "50% 多数线", color=AMBER, fontsize=9, ha="center", va="bottom")
    for yi, (label, value, group, color, fraction) in zip(y, signals):
        ax.text(-2.5, yi, label, ha="right", va="center", color=INK, fontsize=10.5)
        ax.text(value + 1.3, yi + 0.05, f"{value:.1f}%", ha="left", va="center", color=INK, fontsize=11, fontweight="bold")
        ax.text(value + 1.3, yi - 0.20, fraction, ha="left", va="center", color=MUTED, fontsize=7.8)
    ax.set_xlim(0, 107)
    ax.set_ylim(-0.8, len(signals) - 0.2)
    ax.set_yticks([])
    ax.set_xticks([0, 25, 50, 75, 100])
    ax.set_xticklabels(["0%", "25%", "50%", "75%", "100%"], color=MUTED)

    legend_items = [
        Patch(facecolor=RISK_CATEGORY_COLORS["睡眠状态"], label="睡眠状态"),
        Patch(facecolor=RISK_CATEGORY_COLORS["手机使用"], label="手机使用"),
        Patch(facecolor=RISK_CATEGORY_COLORS["学业压力"], label="学业压力"),
        Patch(facecolor=RISK_CATEGORY_COLORS["生活方式"], label="生活方式"),
    ]
    fig.legend(
        handles=legend_items,
        loc="lower right",
        bbox_to_anchor=(0.94, 0.115),
        ncol=4,
        frameon=False,
        fontsize=9,
        labelcolor=INK,
        handlelength=1.2,
    )
    fig.text(
        0.055,
        0.125,
        "咖啡因另列：饮用者 n=40，下午 24 人（60.0%）；多选且分母不同，未并入排名。",
        color=MUTED,
        fontsize=8.6,
    )
    return fig


def render(preview: bool = True):
    return save_and_preview(build_chart(), "02_risk_signal_comparison.png", preview)


if __name__ == "__main__":
    print(render(preview=True))
