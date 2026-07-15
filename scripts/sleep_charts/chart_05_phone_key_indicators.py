# %% Run this cell in VS Code to preview the chart with Jupyter.
import sys
import textwrap
from pathlib import Path

from matplotlib.patches import FancyBboxPatch

PROJECT_ROOT = Path(__file__).resolve().parents[2] if "__file__" in globals() else Path.cwd()
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.sleep_charts.common import (
    BLUE,
    CORAL,
    GRID,
    MUTED,
    N,
    PANEL,
    PURPLE,
    WHITE,
    base_figure,
    save_and_preview,
)


def build_chart():
    cards = [
        ("69.8%", "每天睡前1小时使用手机", 37, PURPLE),
        ("64.2%", "每天使用手机至少6小时", 34, BLUE),
        ("56.6%", "经常或总是因手机推迟睡眠", 30, CORAL),
    ]
    fig = base_figure((12, 7.2), "手机正在挤压睡眠时间", "三个指标分别来自睡前频率、全天时长与自报睡眠推迟")
    ax = fig.add_axes([0.04, 0.11, 0.92, 0.73])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    for i, (value, label, count, color) in enumerate(cards):
        x = 0.045 + i * 0.32
        card = FancyBboxPatch((x, 0.14), 0.28, 0.70, boxstyle="round,pad=0.018,rounding_size=0.03", facecolor=PANEL, edgecolor=GRID, linewidth=1.3)
        ax.add_patch(card)
        ax.text(x + 0.14, 0.67, value, ha="center", fontsize=31, fontweight="bold", color=color)
        ax.text(x + 0.14, 0.53, f"{count}/{N}人", ha="center", fontsize=11, color=MUTED)
        ax.text(x + 0.14, 0.43, "\n".join(textwrap.wrap(label, 12)), ha="center", va="top", fontsize=12, color=WHITE, linespacing=1.45)
        ax.add_patch(FancyBboxPatch((x + 0.035, 0.22), 0.21, 0.035, boxstyle="round,pad=0.006", facecolor=GRID, edgecolor="none"))
        ax.add_patch(FancyBboxPatch((x + 0.035, 0.22), 0.21 * count / N, 0.035, boxstyle="round,pad=0.006", facecolor=color, edgecolor="none"))
    return fig


def render(preview: bool = True):
    return save_and_preview(build_chart(), "05_phone_key_indicators.png", preview)


if __name__ == "__main__":
    print(render(preview=True))

# %%
