# %% Run this cell in VS Code to preview the chart with Jupyter.
import sys
from pathlib import Path

import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[2] if "__file__" in globals() else Path.cwd()
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.sleep_charts.common import (
    AMBER,
    BG,
    BLUE,
    GRID,
    LAVENDER,
    PURPLE,
    WHITE,
    base_figure,
    clean_axis,
    save_and_preview,
)


def build_chart():
    items = [
        ("控制使用时间越来越困难", 3.43),
        ("无法使用手机时烦躁或焦虑", 3.04),
        ("使用时间比预想更长", 3.55),
        ("他人抱怨我过度使用手机", 2.51),
        ("因手机耽误学业或工作", 2.70),
        ("用手机逃避现实问题", 2.92),
        ("无聊或沮丧时用手机缓解", 3.70),
        ("减少使用时间但未成功", 3.11),
        ("手机是生活不可或缺的一部分", 3.89),
        ("需要更久使用才能获得满足", 2.94),
        ("手机减少了面对面交流", 2.85),
        ("使用时感觉时间过得更快", 3.58),
        ("上课、开会或吃饭也忍不住看", 3.62),
        ("半夜醒来时查看手机", 2.75),
        ("手机使用引起身体不适", 3.19),
    ]
    items = sorted(items, key=lambda item: item[1])
    labels = [item[0] for item in items]
    values = np.array([item[1] for item in items])
    colors = [AMBER if value >= 3.55 else PURPLE if value >= 3.19 else BLUE for value in values]

    fig = base_figure((12, 11), "手机依赖不仅是时长问题", "15项行为按平均分排序｜1=从不，5=总是；虚线为整体平均分3.19")
    ax = fig.add_axes([0.33, 0.09, 0.60, 0.79])
    y = np.arange(len(labels))
    clean_axis(ax, "x")
    ax.hlines(y, 1, values, color=GRID, linewidth=3)
    ax.scatter(values, y, s=150, color=colors, edgecolor=BG, linewidth=1.5, zorder=3)
    ax.axvline(3.19, color=LAVENDER, linestyle=(0, (4, 4)), linewidth=1.5, alpha=0.85)
    for yi, value in zip(y, values):
        ax.text(value + 0.08, yi, f"{value:.2f}", va="center", fontsize=9.5, color=WHITE, fontweight="bold")
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=9.8, color=WHITE)
    ax.set_xlim(1, 5.15)
    ax.set_xticks([1, 2, 3, 4, 5])
    ax.set_xlabel("平均分", fontsize=10)
    return fig


def render(preview: bool = True):
    return save_and_preview(build_chart(), "06_phone_behavior_lollipop.png", preview)


if __name__ == "__main__":
    print(render(preview=True))

# %%
