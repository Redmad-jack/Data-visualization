# %% Run this cell in VS Code to preview the chart with Jupyter.
import sys
from pathlib import Path

import numpy as np
from matplotlib.colors import LinearSegmentedColormap, Normalize, TwoSlopeNorm
from matplotlib.patches import Patch, Rectangle

PROJECT_ROOT = Path(__file__).resolve().parents[2] if "__file__" in globals() else Path.cwd()
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.story_charts.common import (
    AMBER,
    BG,
    GRID,
    INK,
    MUTED,
    N,
    PHONE_CATEGORY_COLORS,
    PHONE_HEATMAP_COLORS,
    THEME,
    add_panel,
    best_text_color,
    clean_axis,
    save_and_preview,
    story_figure,
)


def build_chart():
    items = [
        ("控制使用时间越来越困难", "时间失控", [4, 6, 14, 21, 8]),
        ("无手机时烦躁或焦虑", "心理依赖", [7, 11, 14, 15, 6]),
        ("使用时间比预想更长", "时间失控", [4, 5, 12, 22, 10]),
        ("他人抱怨过度使用", "功能损害", [12, 15, 18, 3, 5]),
        ("因手机耽误学业或工作", "功能损害", [9, 15, 17, 7, 5]),
        ("用手机逃避现实问题", "心理依赖", [9, 10, 17, 10, 7]),
        ("无聊或沮丧时用手机缓解", "心理依赖", [3, 3, 13, 22, 12]),
        ("减少使用尝试未成功", "时间失控", [6, 7, 22, 11, 7]),
        ("手机是生活不可或缺的一部分", "心理依赖", [3, 3, 8, 22, 17]),
        ("需要更久使用才能获得满足", "心理依赖", [5, 14, 19, 9, 6]),
        ("减少面对面交流", "功能损害", [9, 13, 16, 7, 8]),
        ("使用时感觉时间过得更快", "时间失控", [2, 5, 15, 22, 9]),
        ("上课、开会或吃饭也忍不住看", "场景侵入", [2, 4, 15, 23, 9]),
        ("半夜醒来时查看手机", "场景侵入", [15, 7, 12, 14, 5]),
        ("手机使用引起身体不适", "功能损害", [5, 9, 17, 15, 7]),
    ]
    category_order = ["心理依赖", "时间失控", "场景侵入", "功能损害"]
    category_colors = PHONE_CATEGORY_COLORS
    weights = np.arange(1, 6)

    enriched = []
    for label, category, counts in items:
        count_array = np.asarray(counts)
        mean = float(count_array @ weights / N)
        top_two = float(count_array[3:].sum() / N * 100)
        enriched.append((label, category, count_array, mean, top_two))
    enriched.sort(key=lambda item: (category_order.index(item[1]), -item[3]))

    labels = [item[0] for item in enriched]
    categories = [item[1] for item in enriched]
    counts = np.vstack([item[2] for item in enriched])
    means = np.array([item[3] for item in enriched])
    top_two = np.array([item[4] for item in enriched])
    values = counts / N * 100

    fig = story_figure(
        (17, 13),
        "“不可或缺感”居首，手机问题从心理依赖延伸到日常场景",
        "热力矩阵呈现五档回答分布，右侧同时给出平均分与“经常＋总是”比例；分类用于组织题目，不代表临床诊断。",
        "03",
    )
    add_panel(fig, (0.025, 0.065, 0.95, 0.78))

    cmap = LinearSegmentedColormap.from_list(
        "phone_story",
        PHONE_HEATMAP_COLORS,
    )
    color_norm = TwoSlopeNorm(vmin=0, vcenter=20, vmax=45) if THEME == "duotone" else Normalize(vmin=0, vmax=45)
    ax_heat = fig.add_axes([0.335, 0.115, 0.405, 0.665])
    ax_heat.set_facecolor("none")
    image = ax_heat.imshow(values, cmap=cmap, norm=color_norm, aspect="auto")
    ax_heat.set_xlim(-0.70, 4.5)
    ax_heat.set_xticks(np.arange(5))
    ax_heat.set_xticklabels(["从不", "偶尔", "有时", "经常", "总是"], color=INK, fontsize=10)
    ax_heat.xaxis.tick_top()
    ax_heat.set_yticks(np.arange(len(labels)))
    ax_heat.set_yticklabels(labels, color=INK, fontsize=9.3)
    ax_heat.tick_params(length=0, pad=8)
    for spine in ax_heat.spines.values():
        spine.set_visible(False)
    ax_heat.set_xticks(np.arange(-0.5, 5, 1), minor=True)
    ax_heat.set_yticks(np.arange(-0.5, len(labels), 1), minor=True)
    ax_heat.grid(which="minor", color=BG, linewidth=2)
    for row in range(values.shape[0]):
        stripe = Rectangle((-0.66, row - 0.42), 0.10, 0.84, facecolor=category_colors[categories[row]], edgecolor="none")
        ax_heat.add_patch(stripe)
        for column in range(values.shape[1]):
            label_color = best_text_color(cmap(color_norm(values[row, column])))
            ax_heat.text(
                column,
                row,
                f"{values[row, column]:.1f}%",
                ha="center",
                va="center",
                color=label_color,
                fontsize=7.8,
                fontweight="bold",
            )

    ax_summary = fig.add_axes([0.775, 0.115, 0.175, 0.665])
    ax_summary.set_facecolor("none")
    clean_axis(ax_summary, "x")
    y = np.arange(len(labels))
    ax_summary.hlines(y, 1, 5, color=GRID, linewidth=2.2)
    dot_colors = [category_colors[category] for category in categories]
    ax_summary.scatter(means, y, s=95, color=dot_colors, edgecolor=BG, linewidth=1.2, zorder=3)
    for yi, mean, share in zip(y, means, top_two):
        ax_summary.text(mean + 0.10, yi, f"{mean:.2f}", va="center", color=INK, fontsize=8.5, fontweight="bold")
        ax_summary.text(5.45, yi, f"{share:.1f}%", va="center", ha="center", color=AMBER, fontsize=8.3)
    ax_summary.set_xlim(1, 6.0)
    ax_summary.set_ylim(len(labels) - 0.5, -0.5)
    ax_summary.set_yticks([])
    ax_summary.set_xticks([1, 2, 3, 4, 5])
    ax_summary.set_xticklabels(["1", "2", "3", "4", "5"], color=MUTED, fontsize=8.5)
    ax_summary.xaxis.tick_top()
    ax_summary.set_title("平均分                         经常＋总是", color=INK, fontsize=10, pad=12)

    category_handles = [Patch(facecolor=category_colors[name], label=name) for name in category_order]
    fig.legend(
        handles=category_handles,
        loc="lower left",
        bbox_to_anchor=(0.335, 0.070),
        ncol=4,
        frameon=False,
        fontsize=9,
        labelcolor=INK,
        handlelength=1.2,
    )
    colorbar_axis = fig.add_axes([0.955, 0.22, 0.012, 0.45])
    colorbar = fig.colorbar(image, cax=colorbar_axis)
    colorbar.outline.set_visible(False)
    colorbar.ax.tick_params(colors=MUTED, labelsize=7.5)
    colorbar.set_label("单元格占比", color=MUTED, fontsize=8.5)
    return fig


def render(preview: bool = True):
    return save_and_preview(build_chart(), "03_phone_behavior_composite.png", preview)


if __name__ == "__main__":
    print(render(preview=True))
