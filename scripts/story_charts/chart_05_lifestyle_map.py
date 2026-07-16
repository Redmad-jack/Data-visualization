# %% Run this cell in VS Code to preview the chart with Jupyter.
import sys
from pathlib import Path

import numpy as np
from matplotlib.colors import LinearSegmentedColormap, Normalize

PROJECT_ROOT = Path(__file__).resolve().parents[2] if "__file__" in globals() else Path.cwd()
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.story_charts.common import (
    ACTIVITY_HEATMAP_COLORS,
    ACTIVITY_MEAN_COLORS,
    BG,
    CAFFEINE_REASON_COLOR,
    CAFFEINE_TIME_COLOR,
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


def horizontal_bars(ax, labels, values, color, maximum=100):
    y = np.arange(len(labels))
    ax.barh(y, values, height=0.48, color=color, alpha=0.92)
    ax.scatter(values, y, s=70, color=BG, edgecolor=color, linewidth=1.5, zorder=3)
    for yi, value in zip(y, values):
        ax.text(value + 1.5, yi, f"{value:.1f}%", va="center", color=INK, fontsize=9.5, fontweight="bold")
    ax.set_xlim(0, maximum)
    ax.set_yticks(y)
    ax.set_yticklabels(labels, color=INK, fontsize=10.5)
    ax.invert_yaxis()
    ax.set_xticks(np.arange(0, maximum + 1, 20))
    ax.set_xticklabels([f"{value}%" for value in range(0, maximum + 1, 20)], color=MUTED, fontsize=8.5)
    clean_axis(ax, "x")


def build_chart():
    activity_labels = ["剧烈运动", "中等强度运动", "步行 ≥ 10 分钟"]
    activity_counts = np.array(
        [
            [27, 5, 6, 5, 5, 2, 3, 0],
            [24, 8, 6, 1, 5, 4, 3, 2],
            [6, 3, 7, 6, 11, 3, 1, 16],
        ]
    )
    activity_shares = activity_counts / N * 100
    activity_means = activity_counts @ np.arange(8) / N

    caffeine_time_labels = ["下午（12:00–18:00）", "上午（10:00–12:00）", "早晨（06:00–10:00）", "晚上（18:00 后）"]
    caffeine_time_counts = np.array([24, 16, 15, 1])
    caffeine_time_values = caffeine_time_counts / 40 * 100

    caffeine_reason_labels = ["提神醒脑", "习惯性饮用", "提高学习效率", "应对压力或疲劳", "社交需要"]
    caffeine_reason_counts = np.array([30, 22, 14, 9, 1])
    caffeine_reason_values = caffeine_reason_counts / 40 * 100

    fig = story_figure(
        (17, 12),
        "生活方式呈现两个反差：剧烈运动稀缺，咖啡因更多出现在下午",
        "运动用完整的每周天数分布呈现；咖啡因题仅针对 40 名饮用者且允许多选，因此各项比例不应相加。",
        "05",
    )
    add_panel(fig, (0.025, 0.49, 0.95, 0.33))
    add_panel(fig, (0.025, 0.065, 0.455, 0.35))
    add_panel(fig, (0.515, 0.065, 0.46, 0.35))

    activity_cmap = LinearSegmentedColormap.from_list(
        "activity_story",
        ACTIVITY_HEATMAP_COLORS,
    )
    activity_norm = Normalize(vmin=0, vmax=52)
    ax_heat = fig.add_axes([0.17, 0.555, 0.56, 0.185])
    ax_heat.set_facecolor("none")
    heat = ax_heat.imshow(activity_shares, cmap=activity_cmap, norm=activity_norm, aspect="auto")
    ax_heat.set_xticks(np.arange(8))
    ax_heat.set_xticklabels(["0 天", "1 天", "2 天", "3 天", "4 天", "5 天", "6 天", "7 天"], color=INK, fontsize=9.5)
    ax_heat.set_yticks(np.arange(3))
    ax_heat.set_yticklabels(activity_labels, color=INK, fontsize=11)
    ax_heat.tick_params(length=0, pad=8)
    for spine in ax_heat.spines.values():
        spine.set_visible(False)
    ax_heat.set_xticks(np.arange(-0.5, 8, 1), minor=True)
    ax_heat.set_yticks(np.arange(-0.5, 3, 1), minor=True)
    ax_heat.grid(which="minor", color=BG, linewidth=2)
    for row in range(activity_shares.shape[0]):
        for column in range(activity_shares.shape[1]):
            value = activity_shares[row, column]
            label_color = best_text_color(activity_cmap(activity_norm(value)))
            ax_heat.text(
                column,
                row,
                f"{value:.1f}%",
                ha="center",
                va="center",
                color=label_color,
                fontsize=8.5,
                fontweight="bold",
            )
    ax_heat.set_title("每周运动天数分布（n=53）", loc="left", color=INK, fontsize=14, fontweight="bold", pad=17)

    ax_mean = fig.add_axes([0.785, 0.555, 0.14, 0.185])
    ax_mean.set_facecolor("none")
    y = np.arange(3)
    ax_mean.hlines(y, 0, activity_means, color=GRID, linewidth=4)
    ax_mean.scatter(activity_means, y, s=150, c=ACTIVITY_MEAN_COLORS, edgecolor=BG, linewidth=1.5, zorder=3)
    for yi, value in zip(y, activity_means):
        ax_mean.text(value + 0.12, yi, f"{value:.1f} 天", va="center", color=INK, fontsize=10, fontweight="bold")
    ax_mean.set_xlim(0, 4.2)
    ax_mean.set_ylim(2.5, -0.5)
    ax_mean.set_yticks([])
    ax_mean.set_xticks([0, 1, 2, 3, 4])
    ax_mean.set_xticklabels(["0", "1", "2", "3", "4"], color=MUTED, fontsize=8.5)
    clean_axis(ax_mean, "x")
    ax_mean.set_title("平均每周天数", loc="left", color=INK, fontsize=13, fontweight="bold", pad=17)
    colorbar_axis = fig.add_axes([0.935, 0.56, 0.012, 0.17])
    colorbar = fig.colorbar(heat, cax=colorbar_axis)
    colorbar.outline.set_visible(False)
    colorbar.ax.tick_params(colors=MUTED, labelsize=7.5)
    colorbar.set_label("受访者占比", color=MUTED, fontsize=8.5)

    ax_time = fig.add_axes([0.075, 0.125, 0.355, 0.205])
    ax_time.set_facecolor("none")
    horizontal_bars(ax_time, caffeine_time_labels, caffeine_time_values, CAFFEINE_TIME_COLOR)
    ax_time.set_title("饮用时间｜饮用者 n=40，多选", loc="left", color=INK, fontsize=13.5, fontweight="bold", pad=17)

    ax_reason = fig.add_axes([0.565, 0.125, 0.35, 0.205])
    ax_reason.set_facecolor("none")
    horizontal_bars(ax_reason, caffeine_reason_labels, caffeine_reason_values, CAFFEINE_REASON_COLOR)
    ax_reason.set_title("饮用原因｜饮用者 n=40，多选", loc="left", color=INK, fontsize=13.5, fontweight="bold", pad=17)

    fig.text(0.075, 0.085, "下午饮用 60.0%，明显高于晚间；该题不等同于睡前饮用。", color=MUTED, fontsize=9.3)
    fig.text(0.565, 0.085, "提神是最常见目的（75.0%），其次是习惯性饮用（55.0%）。", color=MUTED, fontsize=9.3)
    return fig


def render(preview: bool = True):
    return save_and_preview(build_chart(), "05_lifestyle_map.png", preview)


if __name__ == "__main__":
    print(render(preview=True))
