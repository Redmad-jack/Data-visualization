# %% Run this cell in VS Code to preview the chart with Jupyter.
import sys
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Circle


PROJECT_ROOT = Path(__file__).resolve().parents[2] if "__file__" in globals() else Path.cwd()
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.sleep_charts.common import (
    INK,
    MUTED,
    N,
    ON_DARK,
    PURPLE,
    REFERENCE_DURATION_COLORS,
    save_and_preview,
)


def build_chart():
    """Build a reference-style dot matrix where every dot represents one person."""
    categories = [
        ("少于5小时", 3, REFERENCE_DURATION_COLORS[0]),
        ("5–5.9小时", 8, REFERENCE_DURATION_COLORS[1]),
        ("6–6.9小时", 21, REFERENCE_DURATION_COLORS[2]),
        ("7小时及以上", 21, REFERENCE_DURATION_COLORS[3]),
    ]
    centers = [7.65, 6.10, 4.20, 1.80]

    fig, ax = plt.subplots(figsize=(10, 7), dpi=160, facecolor="none")
    fig.patch.set_alpha(0)
    ax.set_facecolor("none")
    ax.patch.set_alpha(0)
    ax.set_xlim(-3.0, 10.5)
    ax.set_ylim(0.35, 9.25)
    ax.axis("off")

    # Number badge and title mirror the visual hierarchy of the reference image.
    badge = Circle((-1.95, 8.65), 0.25, facecolor=PURPLE, edgecolor="none")
    ax.add_patch(badge)
    ax.text(-1.95, 8.65, "2", ha="center", va="center", color=ON_DARK, fontsize=12, fontweight="bold")
    ax.text(-1.55, 8.65, "每晚睡眠时长（点阵图）", ha="left", va="center", color=INK, fontsize=20, fontweight="bold")
    ax.text(-2.15, 8.15, "每个圆点代表 1 名受访者 · n = 53", ha="left", va="center", color=MUTED, fontsize=10.5)

    max_cols = 11
    x_step = 0.57
    row_step = 0.63
    dot_size = 155

    for (label, count, color), center_y in zip(categories, centers):
        rows = (count + max_cols - 1) // max_cols
        start_y = center_y + (rows - 1) * row_step / 2

        ax.text(-2.15, center_y, label, ha="left", va="center", color=INK, fontsize=13, fontweight="bold")

        for i in range(count):
            row, col = divmod(i, max_cols)
            ax.scatter(
                col * x_step,
                start_y - row * row_step,
                s=dot_size,
                color=color,
                edgecolor="#FFFFFF",
                linewidth=1.2,
                zorder=3,
            )

        ax.text(6.75, center_y, f"{count} 人", ha="left", va="center", color=INK, fontsize=13, fontweight="bold")
        ax.text(8.10, center_y, f"({count / N:.1%})", ha="left", va="center", color=MUTED, fontsize=12)

    fig.subplots_adjust(left=0.04, right=0.98, top=0.98, bottom=0.04)
    return fig


def render(preview: bool = True) -> Path:
    return save_and_preview(build_chart(), "02_sleep_duration_dot_matrix_reference.png", preview, dpi=220, pad_inches=0.18)


if __name__ == "__main__":
    print(render(preview=False))

# %%
