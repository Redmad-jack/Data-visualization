from __future__ import annotations

import math
import os
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm, to_rgb
from matplotlib.patches import FancyBboxPatch
from PIL import Image, ImageDraw, ImageFont


THEME = os.environ.get("SLEEP_CHART_THEME", "blue_purple")
if THEME not in {"blue_purple", "duotone"}:
    raise ValueError(f"Unsupported sleep chart theme: {THEME}")

OUTPUT_FOLDER = "sleep_chart_suite_duotone" if THEME == "duotone" else "sleep_chart_suite"
OUTPUT_DIR = Path(__file__).resolve().parents[2] / "output" / OUTPUT_FOLDER
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

N = 53
BG = "#FFFFFF"
INK = "#293171"
MUTED = "#6971A5"
ON_DARK = "#FFFFFF" if THEME == "duotone" else "#F2EEFF"

if THEME == "duotone":
    PANEL = "#F4EFF1"
    PANEL_2 = "#EEE8F0"
    GRID = "#E1D9E6"
    PURPLE = "#EF667A"
    LAVENDER = "#AAA0DD"
    BLUE = "#6557C7"
    TEAL = "#877BCF"
    AMBER = "#F18A99"
    CORAL = "#D94F68"
    SOFT = "#F5B0B6"
    BEDTIME_COLORS = ["#6557C7", "#877BCF", "#AAA0DD", "#F4EFF1", "#F5B0B6", "#EF667A"]
    SAMPLE_COLORS = ["#6557C7", "#AAA0DD", "#F4EFF1", "#F5B0B6", "#EF667A"]
    SLEEP_DURATION_COLORS = ["#6557C7", "#AAA0DD", "#F5B0B6", "#EF667A"]
    ORDERED_4_COLORS = SLEEP_DURATION_COLORS
    DIVERGING_5_COLORS = ["#6557C7", "#AAA0DD", "#F4EFF1", "#F5B0B6", "#EF667A"]
    HEATMAP_COLORS = DIVERGING_5_COLORS
    REFERENCE_DURATION_COLORS = ["#EF667A", "#F5B0B6", "#AAA0DD", "#6557C7"]
    FLOW_COLORS = [LAVENDER, BLUE, TEAL, PURPLE]
    FLOW_NODE_COLORS = [PANEL_2, PANEL, PANEL, PANEL_2]
    FLOW_SHADOW = GRID
else:
    PANEL = "#F4F3FF"
    PANEL_2 = "#ECEEFF"
    GRID = "#D7DAF1"
    PURPLE = "#7656D6"
    LAVENDER = "#A58DE8"
    BLUE = "#416FDC"
    TEAL = "#6478CF"
    AMBER = "#8B5EDB"
    CORAL = "#5749B8"
    SOFT = "#B7BFE4"
    BEDTIME_COLORS = ["#C6CDF0", "#AEBBEA", BLUE, "#7885DE", PURPLE, AMBER]
    SAMPLE_COLORS = [BLUE, PURPLE, TEAL, AMBER, CORAL]
    SLEEP_DURATION_COLORS = [TEAL, BLUE, PURPLE, CORAL]
    ORDERED_4_COLORS = [SOFT, LAVENDER, BLUE, PURPLE]
    DIVERGING_5_COLORS = [SOFT, LAVENDER, BLUE, PURPLE, CORAL]
    HEATMAP_COLORS = [PANEL_2, "#C8D0F1", "#91A5E8", BLUE, PURPLE, CORAL]
    REFERENCE_DURATION_COLORS = [CORAL, PURPLE, TEAL, BLUE]
    FLOW_COLORS = [LAVENDER, PURPLE, TEAL, BLUE]
    FLOW_NODE_COLORS = ["#ECEEFF", "#E2E4F8", "#E7E9FA", "#DDE5FA"]
    FLOW_SHADOW = "#AEB8E0"

CHINESE_FONT = "/System/Library/Fonts/Hiragino Sans GB.ttc"
font_manager.fontManager.addfont(CHINESE_FONT)

mpl.rcParams.update(
    {
        "font.family": "Hiragino Sans GB",
        "axes.unicode_minus": False,
        "figure.facecolor": "none",
        "axes.facecolor": "none",
        "savefig.facecolor": "none",
        "savefig.transparent": True,
        "text.color": INK,
        "axes.labelcolor": MUTED,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "axes.edgecolor": GRID,
        "axes.titleweight": "bold",
    }
)


def pct(values: list[int] | np.ndarray, total: int = N) -> np.ndarray:
    return np.asarray(values, dtype=float) / total * 100


def contrast_text(color) -> str:
    red, green, blue = to_rgb(color)
    luminance = 0.2126 * red + 0.7152 * green + 0.0722 * blue
    return ON_DARK if luminance < 0.60 else INK


def phone_score_color(value: float):
    if THEME != "duotone":
        return AMBER if value >= 3.55 else PURPLE if value >= 3.19 else BLUE
    color_map = LinearSegmentedColormap.from_list("phone_score_duotone", DIVERGING_5_COLORS)
    color_norm = TwoSlopeNorm(vmin=2.5, vcenter=3.19, vmax=3.9)
    return color_map(color_norm(value))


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
    fig = plt.figure(figsize=figsize, dpi=160, facecolor="none")
    fig.patch.set_alpha(0)
    fig.text(0.055, 0.955, title, fontsize=24, fontweight="bold", va="top", color=INK)
    fig.text(0.055, 0.905, subtitle, fontsize=11.5, va="top", color=MUTED)
    return fig


def clean_axis(ax, grid_axis: str | None = None) -> None:
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.tick_params(length=0)
    if grid_axis:
        ax.grid(axis=grid_axis, color=GRID, linewidth=0.8, alpha=0.65)
        ax.set_axisbelow(True)


def save_and_preview(
    fig,
    filename: str,
    preview: bool = True,
    *,
    dpi: int = 200,
    pad_inches: float = 0.25,
) -> Path:
    """Save a high-resolution PNG and optionally show it in Jupyter/VS Code."""
    path = OUTPUT_DIR / filename
    fig.savefig(
        path,
        dpi=dpi,
        bbox_inches="tight",
        pad_inches=pad_inches,
        transparent=True,
        facecolor="none",
        edgecolor="none",
    )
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
        facecolor="none",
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
        "RGBA",
        (cols * thumb_w + (cols + 1) * gap, rows * (thumb_h + 52) + (rows + 1) * gap),
        (255, 255, 255, 0),
    )
    draw = ImageDraw.Draw(canvas)
    try:
        font = ImageFont.truetype(CHINESE_FONT, 27)
    except OSError:
        font = ImageFont.load_default()
    for i, path in enumerate(paths):
        with Image.open(path) as source:
            image = source.convert("RGBA")
        image.thumbnail((thumb_w, thumb_h), Image.Resampling.LANCZOS)
        is_single_last = len(paths) % cols == 1 and i == len(paths) - 1
        x = (canvas.width - thumb_w) // 2 if is_single_last else gap + (i % cols) * (thumb_w + gap)
        y = gap + (i // cols) * (thumb_h + 52 + gap)
        image_x = x + (thumb_w - image.width) // 2
        image_y = y + (thumb_h - image.height) // 2
        canvas.alpha_composite(image, (image_x, image_y))
        draw.text((x, y + thumb_h + 12), path.stem, font=font, fill=INK)
    out = OUTPUT_DIR / "sleep_chart_suite_overview.png"
    canvas.save(out)
    return out
