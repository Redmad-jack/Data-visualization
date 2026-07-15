# %% Run this cell in VS Code to preview the chart with Jupyter.
import sys
from pathlib import Path

import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[2] if "__file__" in globals() else Path.cwd()
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.sleep_charts.common import (
    AMBER,
    TEAL,
    WHITE,
    base_figure,
    clean_axis,
    save_and_preview,
)


def build_chart():
    time_labels = ["早晨 6–10点", "上午 10–12点", "下午 12–18点", "晚上 18点后"]
    time_values = [37.5, 40.0, 60.0, 2.5]
    reason_labels = ["提神醒脑", "习惯 / 喜好口味", "提高学习效率", "应对压力与疲劳", "社交需要"]
    reason_values = [75.0, 55.0, 35.0, 22.5, 2.5]

    fig = base_figure((13, 8.4), "咖啡因更多出现在下午，而不是深夜", "仅统计40名饮用者；时间与原因均为多选题，因此比例之和可超过100%")
    axes = fig.subplots(1, 2, gridspec_kw={"left": 0.10, "right": 0.96, "top": 0.78, "bottom": 0.15, "wspace": 0.38})
    for ax, labels, values, title, color in [
        (axes[0], time_labels, time_values, "通常饮用时间", AMBER),
        (axes[1], reason_labels, reason_values, "主要饮用原因", TEAL),
    ]:
        order = np.arange(len(labels))[::-1]
        clean_axis(ax, "x")
        ax.barh(order, values, color=color, height=0.56, alpha=0.95)
        for yi, value in zip(order, values):
            ax.text(value + 1.8, yi, f"{value:g}%", va="center", fontsize=10, fontweight="bold", color=WHITE)
        ax.set_yticks(order)
        ax.set_yticklabels(labels, fontsize=10.5, color=WHITE)
        ax.set_xlim(0, 82)
        ax.set_xticks([0, 20, 40, 60, 80])
        ax.set_xticklabels(["0%", "20%", "40%", "60%", "80%"])
        ax.set_title(title, fontsize=14, color=WHITE, pad=12)
    return fig


def render(preview: bool = True):
    return save_and_preview(build_chart(), "09_caffeine_time_and_reason.png", preview)


if __name__ == "__main__":
    print(render(preview=True))

# %%
