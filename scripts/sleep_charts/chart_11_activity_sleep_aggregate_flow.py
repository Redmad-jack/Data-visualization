# %% Run this cell in VS Code to preview the chart with Jupyter.
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyBboxPatch, PathPatch
from matplotlib.path import Path as MplPath


PROJECT_ROOT = Path(__file__).resolve().parents[2] if "__file__" in globals() else Path.cwd()
OUTPUT_PATH = PROJECT_ROOT / "output" / "sleep_chart_suite" / "11_activity_sleep_aggregate_flow.png"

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


def add_ribbon(ax, x0, y0_low, y0_high, x1, y1_low, y1_high, color, alpha=0.58):
    """Draw a smooth band between two vertical intervals in axes coordinates."""
    dx = x1 - x0
    control = dx * 0.44
    vertices = [
        (x0, y0_low),
        (x0 + control, y0_low),
        (x1 - control, y1_low),
        (x1, y1_low),
        (x1, y1_high),
        (x1 - control, y1_high),
        (x0 + control, y0_high),
        (x0, y0_high),
        (x0, y0_low),
    ]
    codes = [
        MplPath.MOVETO,
        MplPath.CURVE4,
        MplPath.CURVE4,
        MplPath.CURVE4,
        MplPath.LINETO,
        MplPath.CURVE4,
        MplPath.CURVE4,
        MplPath.CURVE4,
        MplPath.CLOSEPOLY,
    ]
    patch = PathPatch(MplPath(vertices, codes), transform=ax.transAxes, facecolor=color, edgecolor="none", alpha=alpha, zorder=1)
    ax.add_patch(patch)


def add_node(ax, x, y, width, height, facecolor, title, detail, text_color="#293171"):
    shadow = FancyBboxPatch(
        (x + 0.006, y - 0.008),
        width,
        height,
        transform=ax.transAxes,
        boxstyle="round,pad=0.014,rounding_size=0.027",
        facecolor="#AEB8E0",
        edgecolor="none",
        alpha=0.20,
        zorder=2,
    )
    node = FancyBboxPatch(
        (x, y),
        width,
        height,
        transform=ax.transAxes,
        boxstyle="round,pad=0.014,rounding_size=0.027",
        facecolor=facecolor,
        edgecolor="#D7DAF1",
        linewidth=1.6,
        zorder=3,
    )
    ax.add_patch(shadow)
    ax.add_patch(node)
    ax.text(x + width / 2, y + height * 0.62, title, transform=ax.transAxes, ha="center", va="center", color=text_color, fontsize=13.5, fontweight="bold", zorder=4)
    ax.text(x + width / 2, y + height * 0.30, detail, transform=ax.transAxes, ha="center", va="center", color="#6971A5", fontsize=10.5, zorder=4)


def build_chart():
    # Collected aggregate data, n=53.
    activity_low = 24 + 8 + 6  # moderate-intensity activity on 0, 1, or 2 days
    activity_high = 1 + 5 + 4 + 3 + 2  # moderate-intensity activity on 3–7 days
    sleep_at_least_7 = 21
    sleep_under_7 = 21 + 8 + 3

    assert activity_low + activity_high == N
    assert sleep_at_least_7 + sleep_under_7 == N

    fig, ax = plt.subplots(figsize=(11, 6.6), dpi=160, facecolor="none")
    fig.patch.set_alpha(0)
    ax.set_facecolor("none")
    ax.patch.set_alpha(0)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    fig.text(0.055, 0.935, "运动较少者占 71.7%，睡眠不足者占 60.4%", color="#293171", fontsize=24, fontweight="bold", va="top")
    fig.text(0.055, 0.875, "中等强度运动与每晚睡眠时长的两侧汇总分布", color="#6971A5", fontsize=12, va="top")

    left_x, node_w, node_h = 0.055, 0.245, 0.205
    center_x, center_y, center_h = 0.500, 0.355, 0.25
    right_x = 0.700
    top_y, bottom_y = 0.57, 0.205

    # Band widths are proportional within each side. They merge into the sample
    # node before branching again, so they do not claim person-level cross-flows.
    band_scale = 0.00375

    left_top_thickness = activity_low * band_scale
    left_bottom_thickness = activity_high * band_scale
    center_left_top = (center_y + center_h - left_top_thickness - 0.022, center_y + center_h - 0.022)
    center_left_bottom = (center_y + 0.022, center_y + 0.022 + left_bottom_thickness)
    add_ribbon(
        ax,
        left_x + node_w,
        top_y + node_h / 2 - left_top_thickness / 2,
        top_y + node_h / 2 + left_top_thickness / 2,
        center_x,
        *center_left_top,
        "#A58DE8",
        0.58,
    )
    add_ribbon(
        ax,
        left_x + node_w,
        bottom_y + node_h / 2 - left_bottom_thickness / 2,
        bottom_y + node_h / 2 + left_bottom_thickness / 2,
        center_x,
        *center_left_bottom,
        "#7656D6",
        0.58,
    )

    right_top_thickness = sleep_at_least_7 * band_scale
    right_bottom_thickness = sleep_under_7 * band_scale
    center_right_top = (center_y + center_h - right_top_thickness - 0.022, center_y + center_h - 0.022)
    center_right_bottom = (center_y + 0.022, center_y + 0.022 + right_bottom_thickness)
    add_ribbon(
        ax,
        center_x,
        *center_right_top,
        right_x,
        top_y + node_h / 2 - right_top_thickness / 2,
        top_y + node_h / 2 + right_top_thickness / 2,
        "#6478CF",
        0.58,
    )
    add_ribbon(
        ax,
        center_x,
        *center_right_bottom,
        right_x,
        bottom_y + node_h / 2 - right_bottom_thickness / 2,
        bottom_y + node_h / 2 + right_bottom_thickness / 2,
        "#416FDC",
        0.60,
    )

    add_node(ax, left_x, top_y, node_w, node_h, "#ECEEFF", "运动不足", f"中等强度 0–2 天｜{activity_low} 人（{activity_low / N:.1%}）")
    add_node(ax, left_x, bottom_y, node_w, node_h, "#E2E4F8", "运动充足", f"中等强度 ≥3 天｜{activity_high} 人（{activity_high / N:.1%}）")
    add_node(ax, right_x, top_y, node_w, node_h, "#E7E9FA", "睡眠 ≥7 小时", f"{sleep_at_least_7} 人（{sleep_at_least_7 / N:.1%}）")
    add_node(ax, right_x, bottom_y, node_w, node_h, "#DDE5FA", "睡眠 <7 小时", f"{sleep_under_7} 人（{sleep_under_7 / N:.1%}）")

    fig.text(
        0.5,
        0.055,
        "注：带宽只表示左右两侧各自的总体人数；原始汇总报告不含逐人交叉表，因此不表示运动与睡眠之间的个体流向或因果关系。",
        ha="center",
        color="#6971A5",
        fontsize=9.6,
    )
    fig.subplots_adjust(left=0.02, right=0.98, top=0.86, bottom=0.09)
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
