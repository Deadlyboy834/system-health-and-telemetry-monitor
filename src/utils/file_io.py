import csv
import json
from pathlib import Path
from typing import Any, Collection

from src.utils.paths import CONFIG, LOGS

def _get_chosen_json_file(path: Path, data: str = "{}") -> dict[str, Any]:
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(data=data, encoding="utf-8")

    return json.loads(path.read_text(encoding="utf-8"))

def get_config() -> dict[str, Any]:
    default_config: dict[str, Any] = {
        "warning_thresholds": {
            "normal": 1,
            "warning": 2,
            "critical": 3
        },
        "resource_usage_levels": {
            "normal": "NORMAL",
            "warning": "WARNING",
            "critical": "CRITICAL"
        },
        "telemetry": {
            "update_frequency": 1,
            "ui_refresh_frequency": 20,
            "fields": {
                "cpu_usage_percentage": {
                    "label": "Processor Usage",
                    "log": True,
                    "user": True
                },
                "ram_usage_percentage": {
                    "label": "Memory Usage",
                    "log": True,
                    "user": True
                },
                "disk_usage_percentage": {
                    "label": "Disk Usage",
                    "log": True,
                    "user": True
                },
                "system_uptime": {
                    "label": "System Uptime",
                    "log": True,
                    "user": True
                },
                "system_host_name": {
                    "label": "Hostname",
                    "log": True,
                    "user": True
                },
                "system_os": {
                    "label": "Operating System",
                    "log": True,
                    "user": True
                },
                "num_cpu_cores": {
                    "label": "CPU Cores",
                    "log": True,
                    "user": True
                },
                "total_ram": {
                    "label": "Total RAM",
                    "log": True,
                    "user": True
                },
                "disk_capacity": {
                    "label": "Disk Capacity",
                    "log": True,
                    "user": True
                },
                "status_number": {
                    "label": "Status Number",
                    "log": False,
                    "user": True
                },
                "system_status": {
                    "label": "System Status",
                    "log": False,
                    "user": True
                },
                "timestamp": {
                    "label": "Timestamp",
                    "log": True,
                    "user": False
                }
            },
            "logs_initialized": False
        },
        "input": {
            "cursor_refresh_rate": 0.1
        }
    }

    return _get_chosen_json_file(
        CONFIG,
        data=json.dumps(default_config, indent=4)
    )

def update_config(new_config: dict[str, Any]) -> None:
    with CONFIG.open(mode="w", encoding="utf-8") as file:
        json.dump(new_config, file, indent=4)

def get_logs() -> list[dict[str, Any]]:
    path: Path = LOGS

    with path.open(mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader[str](file)
        return list[dict[str | Any, str | Any]](reader)

def initialize_logs() -> None:
    LOGS.touch(exist_ok=True)

def initialize_logs_headers(headers: Collection[str]) -> None:
    if not _has_headers():
        with LOGS.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter[str](file, fieldnames=headers)
            writer.writeheader()

def update_logs(data: dict[str, Any], headers: Collection[str]) -> None:
    with LOGS.open("a", newline="", encoding="utf-8") as file:
        csv.DictWriter[str](file, fieldnames=headers).writerow(data)

def _has_headers() -> bool:
    path: Path = LOGS

    with path.open(mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader[str](file)

        return reader.fieldnames is not None