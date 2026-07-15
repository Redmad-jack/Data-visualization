from __future__ import annotations

import math
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager
from matplotlib.patches import FancyBboxPatch
from PIL import Image, ImageDraw, ImageFont


OUTPUT_DIR = Path(__file__).resolve().parents[2] / "output" / "sleep_chart_suite"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

N = 53
BG = "#08172F"
PANEL = "#10264B"
PANEL_2 = "#162E57"
WHITE = "#F7FAFF"
MUTED = "#A8B8D4"
GRID = "#2B4168"
PURPLE = "#9B72F2"
LAVENDER = "#C7B5FF"
BLUE = "#63A7FF"
TEAL = "#56D4C2"
AMBER = "#F7B955"
CORAL = "#FF7F91"
SOFT = "#647595"

CHINESE_FONT = "/System/Library/Fonts/Hiragino Sans GB.ttc"
font_manager.fontManager.addfont(CHINESE_FONT)

mpl.rcParams.update(
    {
        "font.family": "Hiragino Sans GB",
        "axes.unicode_minus": False,
        "figure.facecolor": BG,
        "axes.facecolor": BG,
        "savefig.facecolor": BG,
        "text.color": WHITE,
        "axes.labelcolor": MUTED,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "axes.edgecolor": GRID,
        "axes.titleweight": "bold",
    }
)


def pct(values: list[int] | np.ndarray, total: int = N) -> np.ndarray:
    return np.asarray(values, dtype=float) / total * 100


def validate() -> None:
    groups = {
        "bedtime": [1, 1, 3, 12, 17, 19],
        "sleep_duration": [21, 21, 8, 3],
        "sleep_quality": [7, 25, 14, 7],
        "daytime_drowsiness": [12, 13, 14, 14],
        "efficiency_decline": [12, 12, 18, 11],
        "daytime_nap": [17, 5, 14, 17],
        "academic_stress": [1, 10, 14, 23, 5],
        "vigorous_days": [27, 5, 6, 5, 5, 2, 3, 0],
        "moderate_days": [24, 8, 6, 1, 5, 4, 3, 2],
        "walking_days": [6, 3, 7, 6, 11, 3, 1, 16],
    }
    for name, values in groups.items():
        assert sum(values) == N, f"{name} does not sum to {N}"
    assert sum([13, 15, 13, 5, 7]) == N
    assert sum([3, 11, 9, 16, 14]) == N


def base_figure(figsize: tuple[float, float], title: str, subtitle: str):
    fig = plt.figure(figsize=figsize, dpi=160)
    fig.patch.set_facecolor(BG)
    fig.text(0.055, 0.955, title, fontsize=24, fontweight="bold", va="top", color=WHITE)
    fig.text(0.055, 0.905, subtitle, fontsize=11.5, va="top", color=MUTED)
    return fig


def clean_axis(ax, grid_axis: str | None = None) -> None:
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.tick_params(length=0)
    if grid_axis:
        ax.grid(axis=grid_axis, color=GRID, linewidth=0.8, alpha=0.65)
        ax.set_axisbelow(True)


def save_and_preview(fig, filename: str, preview: bool = True) -> Path:
    """Save a high-resolution PNG and optionally show it in Jupyter/VS Code."""
    path = OUTPUT_DIR / filename
    fig.savefig(path, dpi=200, bbox_inches="tight", pad_inches=0.25)
    if preview:
        plt.show()
    else:
        plt.close(fig)
    return path


def rounded_panel(ax, xy=(0.03, 0.08), width=0.94, height=0.78) -> None:
    panel = FancyBboxPatch(
        xy,
        width,
        height,
        transform=ax.transAxes,
        boxstyle="round,pad=0.016,rounding_size=0.025",
        facecolor=PANEL,
        edgecolor=GRID,
        linewidth=1.2,
        zorder=-10,
    )
    ax.add_patch(panel)


def build_overview(paths: list[Path]) -> Path:
    thumb_w, thumb_h = 820, 540
    gap = 34
    cols = 2
    rows = math.ceil(len(paths) / cols)
    canvas = Image.new(
        "RGB",
        (cols * thumb_w + (cols + 1) * gap, rows * (thumb_h + 52) + (rows + 1) * gap),
        BG,
    )
    draw = ImageDraw.Draw(canvas)
    try:
        font = ImageFont.truetype(CHINESE_FONT, 27)
    except OSError:
        font = ImageFont.load_default()
    for i, path in enumerate(paths):
        image = Image.open(path).convert("RGB")
        image.thumbnail((thumb_w, thumb_h), Image.Resampling.LANCZOS)
        x = gap + (i % cols) * (thumb_w + gap)
        y = gap + (i // cols) * (thumb_h + 52 + gap)
        panel = Image.new("RGB", (thumb_w, thumb_h), PANEL)
        px = (thumb_w - image.width) // 2
        py = (thumb_h - image.height) // 2
        panel.paste(image, (px, py))
        canvas.paste(panel, (x, y))
        draw.text((x, y + thumb_h + 12), path.stem, font=font, fill=WHITE)
    out = OUTPUT_DIR / "sleep_chart_suite_overview.jpg"
    canvas.save(out, quality=92)
    return out
