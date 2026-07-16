from __future__ import annotations

import argparse
import importlib
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.sleep_charts.common import build_overview, validate


CHART_MODULES = [
    "scripts.sleep_charts.chart_00_sample_overview",
    "scripts.sleep_charts.chart_01_bedtime_rose",
    "scripts.sleep_charts.chart_02_sleep_duration_dot_matrix",
    "scripts.sleep_charts.chart_02_sleep_duration_dot_matrix_reference",
    "scripts.sleep_charts.chart_03_sleep_quality_diverging",
    "scripts.sleep_charts.chart_04_daytime_consequences",
    "scripts.sleep_charts.chart_05_phone_key_indicators",
    "scripts.sleep_charts.chart_06_phone_behavior_lollipop",
    "scripts.sleep_charts.chart_07_academic_stress_likert",
    "scripts.sleep_charts.chart_08_physical_activity_distribution",
    "scripts.sleep_charts.chart_09_caffeine_time_and_reason",
    "scripts.sleep_charts.chart_10_phone_likert_heatmap",
    "scripts.sleep_charts.chart_11_activity_sleep_aggregate_flow",
]


def main(preview: bool = False) -> None:
    validate()
    paths = []
    for module_name in CHART_MODULES:
        module = importlib.import_module(module_name)
        paths.append(module.render(preview=preview))

    overview = build_overview(paths)
    print(f"Generated {len(paths)} charts")
    for path in paths:
        print(path)
    print(overview)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate the complete student sleep chart suite.")
    parser.add_argument(
        "--preview",
        action="store_true",
        help="Show each chart interactively in addition to saving it.",
    )
    args = parser.parse_args()
    main(preview=args.preview)
