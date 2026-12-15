from pathlib import Path

import sys

if getattr(sys, "frozen", False):
    ROOT = Path(sys.executable).resolve().parent
else:
    ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "data" / "config.json"
LOGS = ROOT / "data" / "telemetry_logs.csv"