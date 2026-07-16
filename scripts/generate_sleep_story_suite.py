from __future__ import annotations

import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.story_charts import (
    chart_01_sleep_three_layer_profile,
    chart_02_risk_signal_comparison,
    chart_03_phone_behavior_composite,
    chart_04_daytime_spillover,
    chart_05_lifestyle_map,
)
from scripts.story_charts.common import THEME, build_overview

if THEME == "duotone":
    from scripts.story_charts import chart_03b_phone_behavior_coolwarm_matrix


def main() -> None:
    modules = [
        chart_01_sleep_three_layer_profile,
        chart_02_risk_signal_comparison,
        chart_03_phone_behavior_composite,
    ]
    if THEME == "duotone":
        modules.append(chart_03b_phone_behavior_coolwarm_matrix)
    modules.extend([chart_04_daytime_spillover, chart_05_lifestyle_map])
    paths = [module.render(preview=False) for module in modules]
    overview = build_overview(paths)
    for path in [*paths, overview]:
        print(path.relative_to(PROJECT_ROOT))


if __name__ == "__main__":
    main()
