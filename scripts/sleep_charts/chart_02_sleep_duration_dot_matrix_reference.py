# %% Run this cell in VS Code to preview the chart with Jupyter.
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Circle


PROJECT_ROOT = Path(__file__).resolve().parents[2] if "__file__" in globals() else Path.cwd()
OUTPUT_PATH = PROJECT_ROOT / "output" / "sleep_chart_suite" / "02_sleep_duration_dot_matrix_reference.png"

N = 53
FONT_PATH = "/System/Library/Fonts/Hiragino Sans GB.ttc"
font_manager.fontManager.addfont(FONT_PATH)

mpl.rcParams.update(
    {
        "font.family": "Hiragino Sans GB",
        "axes.unicode_minus": False,
        "figure.facecolor": "none",
        "axes.facecolor": "none",
        "savefig.facecolor": "none",
        "savefig.transparent": True,
    }
)


def build_chart():
    """Build a reference-style dot matrix where every dot represents one person."""
    categories = [
        ("少于5小时", 3, "#5749B8"),
        ("5–5.9小时", 8, "#7656D6"),
        ("6–6.9小时", 21, "#6478CF"),
        ("7小时及以上", 21, "#416FDC"),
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
    badge = Circle((-1.95, 8.65), 0.25, facecolor="#7656D6", edgecolor="none")
    ax.add_patch(badge)
    ax.text(-1.95, 8.65, "2", ha="center", va="center", color="white", fontsize=12, fontweight="bold")
    ax.text(-1.55, 8.65, "每晚睡眠时长（点阵图）", ha="left", va="center", color="#293171", fontsize=20, fontweight="bold")
    ax.text(-2.15, 8.15, "每个圆点代表 1 名受访者 · n = 53", ha="left", va="center", color="#6971A5", fontsize=10.5)

    max_cols = 11
    x_step = 0.57
    row_step = 0.63
    dot_size = 155

    for (label, count, color), center_y in zip(categories, centers):
        rows = (count + max_cols - 1) // max_cols
        start_y = center_y + (rows - 1) * row_step / 2

        ax.text(-2.15, center_y, label, ha="left", va="center", color="#293171", fontsize=13, fontweight="bold")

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

        ax.text(6.75, center_y, f"{count} 人", ha="left", va="center", color="#293171", fontsize=13, fontweight="bold")
        ax.text(8.10, center_y, f"({count / N:.1%})", ha="left", va="center", color="#6971A5", fontsize=12)

    fig.subplots_adjust(left=0.04, right=0.98, top=0.98, bottom=0.04)
    return fig


def render(preview: bool = True) -> Path:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    fig = build_chart()
    fig.savefig(OUTPUT_PATH, dpi=220, bbox_inches="tight", pad_inches=0.18, transparent=True, facecolor="none", edgecolor="none")
    if preview:
        plt.show()
    else:
        plt.close(fig)
    return OUTPUT_PATH


if __name__ == "__main__":
    print(render(preview=False))

# %%
