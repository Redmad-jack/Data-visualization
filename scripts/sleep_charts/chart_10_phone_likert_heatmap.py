# %% Run this cell in VS Code to preview the chart with Jupyter.
import sys
from pathlib import Path

import numpy as np
from matplotlib.colors import LinearSegmentedColormap, Normalize, TwoSlopeNorm

PROJECT_ROOT = Path(__file__).resolve().parents[2] if "__file__" in globals() else Path.cwd()
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.sleep_charts.common import (
    BG,
    HEATMAP_COLORS,
    INK,
    MUTED,
    N,
    ON_DARK,
    THEME,
    base_figure,
    contrast_text,
    save_and_preview,
)


def build_chart():
    row_labels = [
        "控制使用时间越来越困难",
        "无手机时烦躁或焦虑",
        "使用时间比预想更长",
        "他人抱怨过度使用",
        "因手机耽误学业或工作",
        "用手机逃避现实问题",
        "无聊或沮丧时用手机缓解",
        "减少使用尝试未成功",
        "手机是生活不可或缺的一部分",
        "需要更久使用才能获得满足",
        "减少面对面交流",
        "使用时感觉时间过得更快",
        "上课、开会或吃饭也忍不住看",
        "半夜醒来时查看手机",
        "手机使用引起身体不适",
    ]
    counts = np.array(
        [
            [4, 6, 14, 21, 8], [7, 11, 14, 15, 6], [4, 5, 12, 22, 10],
            [12, 15, 18, 3, 5], [9, 15, 17, 7, 5], [9, 10, 17, 10, 7],
            [3, 3, 13, 22, 12], [6, 7, 22, 11, 7], [3, 3, 8, 22, 17],
            [5, 14, 19, 9, 6], [9, 13, 16, 7, 8], [2, 5, 15, 22, 9],
            [2, 4, 15, 23, 9], [15, 7, 12, 14, 5], [5, 9, 17, 15, 7],
        ]
    )
    assert np.all(counts.sum(axis=1) == N)
    values = counts / N * 100
    cmap = LinearSegmentedColormap.from_list("sleep_matrix", HEATMAP_COLORS)
    color_norm = TwoSlopeNorm(vmin=0, vcenter=20, vmax=45) if THEME == "duotone" else Normalize(vmin=0, vmax=45)

    subtitle = (
        "响应分布热力矩阵｜每行合计100%；低于均匀基准20%为冷紫，高于20%为珊瑚粉"
        if THEME == "duotone"
        else "响应分布热力矩阵｜每行合计100%；颜色越亮，选择该频率的人越多"
    )
    fig = base_figure((13, 12), "手机行为的15种表现", subtitle)
    ax = fig.add_axes([0.37, 0.09, 0.56, 0.78])
    image = ax.imshow(values, cmap=cmap, norm=color_norm, aspect="auto")
    ax.set_xticks(np.arange(5))
    ax.set_xticklabels(["从不", "偶尔", "有时", "经常", "总是"], fontsize=10.5, color=INK)
    ax.xaxis.tick_top()
    ax.set_yticks(np.arange(len(row_labels)))
    ax.set_yticklabels(row_labels, fontsize=9.5, color=INK)
    ax.tick_params(length=0, pad=8)
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.set_xticks(np.arange(-0.5, 5, 1), minor=True)
    ax.set_yticks(np.arange(-0.5, len(row_labels), 1), minor=True)
    ax.grid(which="minor", color=BG, linewidth=2)
    for i in range(values.shape[0]):
        for j in range(values.shape[1]):
            label_color = (
                contrast_text(cmap(color_norm(values[i, j])))
                if THEME == "duotone"
                else ON_DARK if values[i, j] >= 24 else INK
            )
            ax.text(j, i, f"{values[i, j]:.1f}%", ha="center", va="center", fontsize=8.2, color=label_color, fontweight="bold")
    colorbar_axis = fig.add_axes([0.94, 0.20, 0.018, 0.55])
    colorbar = fig.colorbar(image, cax=colorbar_axis)
    colorbar.outline.set_visible(False)
    colorbar.ax.tick_params(colors=MUTED, labelsize=8)
    colorbar.set_label("受访者比例", color=MUTED, fontsize=9)
    return fig


def render(preview: bool = True):
    return save_and_preview(build_chart(), "10_phone_likert_heatmap.png", preview)


if __name__ == "__main__":
    print(render(preview=True))

# %%
