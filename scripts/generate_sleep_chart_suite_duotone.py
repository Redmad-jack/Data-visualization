from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

os.environ["SLEEP_CHART_THEME"] = "duotone"

from scripts.generate_sleep_chart_suite import main


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate the 03B-inspired duotone sleep chart suite.")
    parser.add_argument("--preview", action="store_true", help="Show each chart interactively in addition to saving it.")
    args = parser.parse_args()
    main(preview=args.preview)
