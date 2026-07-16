# %% Run this cell in VS Code to preview the chart with Jupyter.
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2] if "__file__" in globals() else Path.cwd()
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.sleep_charts.common import (
    AMBER,
    BG,
    INK,
    MUTED,
    N,
    SLEEP_DURATION_COLORS,
    base_figure,
    save_and_preview,
)


def build_chart():
    categories = [
        ("7小时及以上", 21, SLEEP_DURATION_COLORS[0]),
        ("6–6.9小时", 21, SLEEP_DURATION_COLORS[1]),
        ("5–5.9小时", 8, SLEEP_DURATION_COLORS[2]),
        ("少于5小时", 3, SLEEP_DURATION_COLORS[3]),
    ]
    colors = []
    for _, count, color in categories:
        colors.extend([color] * count)

    fig = base_figure((11, 8), "53名受访者中，32人每晚睡眠不足7小时", "每个圆点代表1名受访者；点阵保留真实样本量，而不是抽象成100个点")
    ax = fig.add_axes([0.10, 0.22, 0.80, 0.58])
    ax.set_aspect("equal")
    cols = 11
    positions = [(i % cols, 4 - i // cols) for i in range(N)]
    for (x, y), color in zip(positions, colors):
        ax.scatter(x, y, s=430, color=color, edgecolor=BG, linewidth=1.7)
    ax.set_xlim(-1, cols)
    ax.set_ylim(-0.8, 5)
    ax.axis("off")

    fig.text(0.82, 0.84, "60.4%", fontsize=28, fontweight="bold", color=AMBER, ha="center")
    fig.text(0.82, 0.795, "睡眠不足7小时", fontsize=11.5, color=MUTED, ha="center")
    x = 0.12
    for label, count, color in categories:
        fig.text(x, 0.13, "●", color=color, fontsize=14)
        fig.text(x + 0.025, 0.132, f"{label}  {count}人", color=INK, fontsize=9.5)
        x += 0.22
    return fig


def render(preview: bool = True):
    return save_and_preview(build_chart(), "02_sleep_duration_dot_matrix.png", preview)


if __name__ == "__main__":
    print(render(preview=True))

# %%
