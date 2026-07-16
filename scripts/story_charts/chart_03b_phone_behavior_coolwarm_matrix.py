# %% Run this cell in VS Code to preview the chart with Jupyter.
import sys
from pathlib import Path

import numpy as np
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm
from matplotlib.patches import Rectangle

PROJECT_ROOT = Path(__file__).resolve().parents[2] if "__file__" in globals() else Path.cwd()
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.story_charts.common import (
    DUOTONE_COLORS,
    GRID,
    INK,
    MUTED,
    N,
    add_panel,
    best_text_color,
    save_and_preview,
    story_figure,
)


RESPONSE_LABELS = ["从不", "偶尔", "有时", "经常", "总是"]
COOLWARM_COLORS = DUOTONE_COLORS


def build_chart():
    items = [
        ("控制使用时间越来越困难", [4, 6, 14, 21, 8]),
        ("无手机时烦躁或焦虑", [7, 11, 14, 15, 6]),
        ("使用时间比预想更长", [4, 5, 12, 22, 10]),
        ("他人抱怨过度使用", [12, 15, 18, 3, 5]),
        ("因手机耽误学业或工作", [9, 15, 17, 7, 5]),
        ("用手机逃避现实问题", [9, 10, 17, 10, 7]),
        ("无聊或沮丧时用手机缓解", [3, 3, 13, 22, 12]),
        ("减少使用尝试未成功", [6, 7, 22, 11, 7]),
        ("手机是生活不可或缺的一部分", [3, 3, 8, 22, 17]),
        ("需要更久使用才能获得满足", [5, 14, 19, 9, 6]),
        ("减少面对面交流", [9, 13, 16, 7, 8]),
        ("使用时感觉时间过得更快", [2, 5, 15, 22, 9]),
        ("上课、开会或吃饭也忍不住看", [2, 4, 15, 23, 9]),
        ("半夜醒来时查看手机", [15, 7, 12, 14, 5]),
        ("手机使用引起身体不适", [5, 9, 17, 15, 7]),
    ]

    weights = np.arange(1, 6)
    enriched = []
    for label, raw_counts in items:
        counts = np.asarray(raw_counts, dtype=int)
        assert counts.sum() == N, f"{label} does not sum to {N}"
        mean = float(counts @ weights / N)
        top_two = float(counts[3:].sum() / N * 100)
        enriched.append((label, counts, mean, top_two))

    # Sorting by weighted mean makes the overall cold-to-warm shift readable as
    # a top-right to bottom-left diagonal without changing any observations.
    enriched.sort(key=lambda item: item[2], reverse=True)
    labels = [item[0] for item in enriched]
    counts = np.vstack([item[1] for item in enriched])
    means = np.asarray([item[2] for item in enriched])
    top_two = np.asarray([item[3] for item in enriched])
    shares = counts / N * 100
    maximum = 45.0
    midpoint = 20.0  # Five equally likely response options would each contain 20%.
    color_norm = TwoSlopeNorm(vmin=0, vcenter=midpoint, vmax=maximum)
    color_map = LinearSegmentedColormap.from_list("phone_share_coolwarm", COOLWARM_COLORS)

    fig = story_figure(
        (15, 13),
        "高比例回答沿矩阵形成由右上向左下的自然斜带",
        "颜色只表示单元格占比：低于均匀基准 20% 为冷色，高于 20% 为暖色；题目按五档加权平均分从高到低排列。",
        "03B",
    )
    add_panel(fig, (0.025, 0.075, 0.95, 0.765))

    ax = fig.add_axes([0.365, 0.165, 0.405, 0.625])
    ax.set_facecolor("none")
    ax.set_xlim(-0.5, 4.5)
    ax.set_ylim(len(labels) - 0.5, -0.5)
    ax.set_xticks(np.arange(5))
    ax.set_xticklabels(RESPONSE_LABELS, color=INK, fontsize=11, fontweight="bold")
    ax.xaxis.tick_top()
    ax.set_yticks(np.arange(len(labels)))
    ax.set_yticklabels(labels, color=INK, fontsize=9.8)
    ax.tick_params(length=0, pad=9)
    for spine in ax.spines.values():
        spine.set_visible(False)

    for row in range(shares.shape[0]):
        for column in range(shares.shape[1]):
            share = float(shares[row, column])
            cell_color = color_map(color_norm(share))
            ax.add_patch(
                Rectangle(
                    (column - 0.47, row - 0.47),
                    0.94,
                    0.94,
                    facecolor=cell_color,
                    edgecolor="#FFFFFF",
                    linewidth=1.7,
                    zorder=1,
                )
            )
            ax.text(
                column,
                row,
                f"{share:.1f}%",
                ha="center",
                va="center",
                color=best_text_color(cell_color),
                fontsize=8.1,
                fontweight="bold",
                zorder=2,
            )

    # Compact numeric summaries preserve the analytical value of the original chart.
    ax_summary = fig.add_axes([0.795, 0.165, 0.155, 0.625])
    ax_summary.set_xlim(0, 1)
    ax_summary.set_ylim(len(labels) - 0.5, -0.5)
    ax_summary.axis("off")
    ax_summary.text(0.23, -0.83, "平均分", ha="center", va="bottom", color=INK, fontsize=10.5, fontweight="bold")
    ax_summary.text(0.76, -0.83, "经常＋总是", ha="center", va="bottom", color=INK, fontsize=10.5, fontweight="bold")
    for row, (mean, share) in enumerate(zip(means, top_two)):
        ax_summary.text(0.23, row, f"{mean:.2f}", ha="center", va="center", color=INK, fontsize=9.2, fontweight="bold")
        ax_summary.text(0.76, row, f"{share:.1f}%", ha="center", va="center", color=COOLWARM_COLORS[-1], fontsize=9.2, fontweight="bold")
        if row < len(labels) - 1:
            ax_summary.hlines(row + 0.5, 0.02, 0.98, color=GRID, linewidth=0.7, alpha=0.70)

    legend_ax = fig.add_axes([0.365, 0.105, 0.405, 0.024])
    legend_values = np.linspace(0, maximum, 600)[None, :]
    legend_ax.imshow(legend_values, cmap=color_map, norm=color_norm, aspect="auto", extent=(0, maximum, 0, 1))
    legend_ax.set_xticks([0, 10, 20, 30, 40, 45])
    legend_ax.set_xticklabels(["0%", "10%", "20%", "30%", "40%", "45%"], color=MUTED, fontsize=8.5)
    legend_ax.set_yticks([])
    legend_ax.tick_params(axis="x", length=0, pad=5)
    for spine in legend_ax.spines.values():
        spine.set_visible(False)
    fig.text(0.345, 0.117, "低比例", ha="right", va="center", color=COOLWARM_COLORS[0], fontsize=10, fontweight="bold")
    fig.text(0.782, 0.117, "高比例", ha="left", va="center", color=COOLWARM_COLORS[-1], fontsize=10, fontweight="bold")
    fig.text(0.572, 0.078, "20% 为五档回答均匀分布时的基准；颜色与回答列的位置无关", ha="center", color=MUTED, fontsize=9.5)
    return fig


def render(preview: bool = True):
    return save_and_preview(build_chart(), "03b_phone_behavior_coolwarm_matrix.png", preview)


if __name__ == "__main__":
    print(render(preview=False))

# %%
