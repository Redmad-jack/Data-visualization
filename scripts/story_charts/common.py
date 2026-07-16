from __future__ import annotations

import math
import os
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.colors import to_rgb
from matplotlib.patches import FancyBboxPatch
from PIL import Image, ImageDraw, ImageFont

THEME = os.getenv("SLEEP_STORY_THEME", "blue_purple").strip().lower()
if THEME not in {"blue_purple", "duotone"}:
    raise ValueError(f"Unsupported SLEEP_STORY_THEME: {THEME}")

IS_DUOTONE = THEME == "duotone"
OUTPUT_FOLDER = "sleep_story_suite_duotone" if IS_DUOTONE else "sleep_story_suite"
OUTPUT_DIR = Path(__file__).resolve().parents[2] / "output" / OUTPUT_FOLDER
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

N = 53
BG = "#FFFFFF"
INK = "#293171"
MUTED = "#6971A5"
DUOTONE_COLD_DARK = "#6557C7"
DUOTONE_COLD = "#877BCF"
DUOTONE_COLD_LIGHT = "#AAA0DD"
DUOTONE_NEUTRAL = "#F4EFF1"
DUOTONE_WARM_LIGHT = "#F5B0B6"
DUOTONE_WARM = "#EF667A"
DUOTONE_WARM_DARK = "#D94F68"
DUOTONE_COLORS = [
    DUOTONE_COLD_DARK,
    DUOTONE_COLD_LIGHT,
    DUOTONE_NEUTRAL,
    DUOTONE_WARM_LIGHT,
    DUOTONE_WARM,
]

if IS_DUOTONE:
    COLD_DARK = DUOTONE_COLD_DARK
    COLD = DUOTONE_COLD
    COLD_LIGHT = DUOTONE_COLD_LIGHT
    NEUTRAL = DUOTONE_NEUTRAL
    WARM_LIGHT = DUOTONE_WARM_LIGHT
    WARM = DUOTONE_WARM
    WARM_DARK = DUOTONE_WARM_DARK

    PANEL = NEUTRAL
    PANEL_2 = NEUTRAL
    ON_DARK = "#FFFFFF"
    CELL_INK = "#20265F"
    GRID = "#D8D2E2"
    PURPLE = COLD_DARK
    LAVENDER = COLD_LIGHT
    BLUE = COLD
    TEAL = COLD_LIGHT
    AMBER = WARM
    CORAL = WARM_DARK
    SOFT = WARM_LIGHT

    BEDTIME_COLORS = [COLD_DARK, COLD, COLD_LIGHT, NEUTRAL, WARM_LIGHT, WARM]
    DURATION_COLORS = [COLD_DARK, COLD_LIGHT, WARM_LIGHT, WARM]
    QUALITY_COLORS = [COLD_DARK, COLD_LIGHT, WARM_LIGHT, WARM]
    DAYTIME_COLORS = [COLD_DARK, COLD_LIGHT, WARM_LIGHT, WARM]
    PHONE_HEATMAP_COLORS = [COLD_DARK, COLD_LIGHT, NEUTRAL, WARM_LIGHT, WARM]
    ACTIVITY_HEATMAP_COLORS = [COLD_DARK, COLD_LIGHT, NEUTRAL, WARM_LIGHT, WARM]
    RISK_CATEGORY_COLORS = {
        "睡眠状态": COLD_DARK,
        "手机使用": COLD_LIGHT,
        "学业压力": WARM,
        "生活方式": WARM_LIGHT,
    }
    PHONE_CATEGORY_COLORS = {
        "心理依赖": COLD_DARK,
        "时间失控": COLD_LIGHT,
        "场景侵入": WARM_LIGHT,
        "功能损害": WARM_DARK,
    }
    ACTIVITY_MEAN_COLORS = [WARM, COLD_LIGHT, COLD_DARK]
    DAYTIME_INTENSITY_COLOR = COLD_DARK
    DAYTIME_REACH_COLOR = WARM
    CAFFEINE_TIME_COLOR = COLD_DARK
    CAFFEINE_REASON_COLOR = WARM
else:
    PANEL = "#F4F3FF"
    PANEL_2 = "#ECEEFF"
    ON_DARK = "#F2EEFF"
    CELL_INK = "#20265F"
    GRID = "#D7DAF1"
    PURPLE = "#7656D6"
    LAVENDER = "#A58DE8"
    BLUE = "#416FDC"
    TEAL = "#6478CF"
    AMBER = "#8B5EDB"
    CORAL = "#5749B8"
    SOFT = "#B7BFE4"

    BEDTIME_COLORS = ["#C6CDF0", "#AEBBEA", BLUE, "#7885DE", PURPLE, AMBER]
    DURATION_COLORS = [TEAL, BLUE, PURPLE, CORAL]
    QUALITY_COLORS = [TEAL, BLUE, PURPLE, CORAL]
    DAYTIME_COLORS = ["#C6CEEC", "#99ABE9", BLUE, PURPLE]
    PHONE_HEATMAP_COLORS = [PANEL_2, "#C8D0F1", "#91A5E8", BLUE, PURPLE, CORAL]
    ACTIVITY_HEATMAP_COLORS = [PANEL_2, "#C7D0F2", "#91A6E8", BLUE, PURPLE]
    RISK_CATEGORY_COLORS = {
        "睡眠状态": PURPLE,
        "手机使用": BLUE,
        "学业压力": CORAL,
        "生活方式": TEAL,
    }
    PHONE_CATEGORY_COLORS = {
        "心理依赖": PURPLE,
        "时间失控": BLUE,
        "场景侵入": AMBER,
        "功能损害": CORAL,
    }
    ACTIVITY_MEAN_COLORS = [CORAL, BLUE, TEAL]
    DAYTIME_INTENSITY_COLOR = TEAL
    DAYTIME_REACH_COLOR = AMBER
    CAFFEINE_TIME_COLOR = PURPLE
    CAFFEINE_REASON_COLOR = AMBER


def _relative_luminance(color) -> float:
    channels = []
    for channel in to_rgb(color):
        channels.append(channel / 12.92 if channel <= 0.04045 else ((channel + 0.055) / 1.055) ** 2.4)
    return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2]


def _contrast_ratio(color_a, color_b) -> float:
    lighter, darker = sorted((_relative_luminance(color_a), _relative_luminance(color_b)), reverse=True)
    return (lighter + 0.05) / (darker + 0.05)


def best_text_color(background) -> str:
    """Choose the higher-contrast label color for a filled chart mark."""

    return max((ON_DARK, CELL_INK), key=lambda color: _contrast_ratio(background, color))


def find_chinese_font() -> tuple[str, str]:
    preferred_names = [
        "Hiragino Sans GB",
        "PingFang SC",
        "Microsoft YaHei",
        "SimHei",
        "Noto Sans CJK SC",
        "Source Han Sans CN",
        "WenQuanYi Micro Hei",
    ]
    fonts_by_name = {font.name: font.fname for font in font_manager.fontManager.ttflist}
    for name in preferred_names:
        if name in fonts_by_name:
            return name, fonts_by_name[name]

    known_paths = [
        Path("/System/Library/Fonts/Hiragino Sans GB.ttc"),
        Path("/System/Library/Fonts/PingFang.ttc"),
        Path("C:/Windows/Fonts/msyh.ttc"),
        Path("C:/Windows/Fonts/simhei.ttf"),
        Path("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"),
    ]
    for path in known_paths:
        if path.exists():
            font_manager.fontManager.addfont(str(path))
            name = font_manager.FontProperties(fname=str(path)).get_name()
            return name, str(path)

    fallback = font_manager.findfont(font_manager.FontProperties(family="DejaVu Sans"))
    return "DejaVu Sans", fallback


FONT_FAMILY, CHINESE_FONT = find_chinese_font()
mpl.rcParams.update(
    {
        "font.family": FONT_FAMILY,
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
        "axes.spines.left": False,
        "axes.spines.right": False,
        "axes.spines.top": False,
        "axes.spines.bottom": False,
        "axes.titleweight": "bold",
    }
)


def story_figure(
    figsize: tuple[float, float],
    title: str,
    subtitle: str,
    number: str,
):
    fig = plt.figure(figsize=figsize, dpi=160, facecolor="none")
    fig.patch.set_alpha(0)
    fig.text(0.045, 0.966, f"DATA STORY  /  {number}", color=AMBER, fontsize=9.5, fontweight="bold", va="top")
    fig.text(0.045, 0.925, title, color=INK, fontsize=27, fontweight="bold", va="top")
    fig.text(0.045, 0.875, subtitle, color=MUTED, fontsize=11.5, va="top")
    return fig


def add_panel(
    fig,
    bounds: tuple[float, float, float, float],
    facecolor: str = "none",
    edgecolor: str = "none",
    rounding: float = 0.018,
) -> None:
    x, y, width, height = bounds
    patch = FancyBboxPatch(
        (x, y),
        width,
        height,
        transform=fig.transFigure,
        boxstyle=f"round,pad=0.008,rounding_size={rounding}",
        facecolor=facecolor,
        edgecolor=edgecolor,
        linewidth=0,
        zorder=-10,
    )
    fig.patches.append(patch)


def clean_axis(ax, grid_axis: str | None = None) -> None:
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.tick_params(length=0)
    if grid_axis:
        ax.grid(axis=grid_axis, color=GRID, linewidth=0.8, alpha=0.55)
        ax.set_axisbelow(True)


def save_and_preview(fig, filename: str, preview: bool = True) -> Path:
    path = OUTPUT_DIR / filename
    fig.savefig(
        path,
        dpi=200,
        bbox_inches="tight",
        pad_inches=0.25,
        transparent=True,
        facecolor="none",
        edgecolor="none",
    )
    if preview:
        plt.show()
    else:
        plt.close(fig)
    return path


def build_overview(paths: list[Path]) -> Path:
    thumb_w, thumb_h = 900, 560
    label_h = 58
    gap = 36
    cols = 2
    rows = math.ceil(len(paths) / cols)
    canvas = Image.new(
        "RGBA",
        (cols * thumb_w + (cols + 1) * gap, rows * (thumb_h + label_h) + (rows + 1) * gap),
        (255, 255, 255, 0),
    )
    draw = ImageDraw.Draw(canvas)
    try:
        font = ImageFont.truetype(CHINESE_FONT, 29)
    except OSError:
        font = ImageFont.load_default()

    display_names = {
        "01_sleep_three_layer_profile": "01  睡眠三层剖面",
        "02_risk_signal_comparison": "02  自报表现比较",
        "03_phone_behavior_composite": "03  手机行为复合矩阵",
        "03b_phone_behavior_coolwarm_matrix": "03B  手机行为冷暖矩阵",
        "04_daytime_spillover": "04  睡眠的日间影响",
        "05_lifestyle_map": "05  生活方式地图",
    }

    for index, path in enumerate(paths):
        with Image.open(path) as source:
            image = source.convert("RGBA")
        image.thumbnail((thumb_w, thumb_h), Image.Resampling.LANCZOS)
        is_single_last = len(paths) % cols == 1 and index == len(paths) - 1
        x = (canvas.width - thumb_w) // 2 if is_single_last else gap + (index % cols) * (thumb_w + gap)
        y = gap + (index // cols) * (thumb_h + label_h + gap)
        image_x = x + (thumb_w - image.width) // 2
        image_y = y + (thumb_h - image.height) // 2
        canvas.alpha_composite(image, (image_x, image_y))
        draw.text((x, y + thumb_h + 13), display_names.get(path.stem, path.stem), font=font, fill=INK)

    out = OUTPUT_DIR / "sleep_story_suite_overview.png"
    canvas.save(out)
    return out
