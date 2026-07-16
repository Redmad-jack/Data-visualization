# %% Run this cell in VS Code to preview the chart with Jupyter.
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2] if "__file__" in globals() else Path.cwd()
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.sleep_charts.common import (
    BG,
    BLUE,
    CORAL,
    INK,
    ON_DARK,
    PURPLE,
    TEAL,
    base_figure,
    clean_axis,
    pct,
    save_and_preview,
)


def build_chart():
    very_good, good, poor, very_poor = pct([7, 25, 14, 7])
    fig = base_figure((11, 6.4), "近四成受访者评价自己的睡眠较差", "以0为分界：左侧为正向评价，右侧为负向评价")
    ax = fig.add_axes([0.10, 0.28, 0.80, 0.38])
    clean_axis(ax)
    ax.axvline(0, color=INK, linewidth=1.2, alpha=0.8)
    ax.barh([0], [-good], left=0, color=TEAL, height=0.48)
    ax.barh([0], [-very_good], left=-good, color=BLUE, height=0.48)
    ax.barh([0], [poor], left=0, color=PURPLE, height=0.48)
    ax.barh([0], [very_poor], left=poor, color=CORAL, height=0.48)
    segments = [
        (-good / 2, good, "尚好"),
        (-good - very_good / 2, very_good, "非常好"),
        (poor / 2, poor, "较差"),
        (poor + very_poor / 2, very_poor, "非常差"),
    ]
    for x, value, label in segments:
        if value >= 8:
            ax.text(x, 0, f"{label}\n{value:.1f}%", ha="center", va="center", fontsize=10, fontweight="bold", color=ON_DARK)
    ax.set_xlim(-65, 45)
    ax.set_ylim(-0.8, 0.8)
    ax.set_yticks([])
    ax.set_xticks([-60, -40, -20, 0, 20, 40])
    ax.set_xticklabels(["60%", "40%", "20%", "0", "20%", "40%"])
    fig.text(0.25, 0.68, "60.4% 正向评价", color=TEAL, fontsize=14, fontweight="bold", ha="center")
    fig.text(0.75, 0.68, "39.6% 负向评价", color=CORAL, fontsize=14, fontweight="bold", ha="center")
    return fig


def render(preview: bool = True):
    return save_and_preview(build_chart(), "03_sleep_quality_diverging.png", preview)


if __name__ == "__main__":
    print(render(preview=True))

# %%
