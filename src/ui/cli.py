from dataclasses import asdict
from datetime import timedelta
from typing import Any, Callable

from rich.table import Table
from src.telemetry.system_telemetry_manager import SystemTelemetry
from src.config import TelemetryConfig

class TelemetryFormatter:
    @staticmethod
    def format_percentage(value: float | int) -> str:
        return f"{value:.2f}%"

    @staticmethod
    def format_bytes(value: int) -> str:
        return f"{value} bytes"

    @staticmethod
    def format_status_number(value: float | int) -> str:
        return f"{value:.2f}"

    @staticmethod
    def format_uptime(value: timedelta) -> str:
        return str(value)

    TELEMETRY_FORMATTERS: dict[str, Callable] = {
        "cpu_usage_percentage": format_percentage,
        "ram_usage_percentage": format_percentage,
        "disk_usage_percentage": format_percentage,
        "total_ram": format_bytes,
        "disk_capacity": format_bytes,
        "status_number": format_status_number,
        "system_uptime": format_uptime,
    }

def get_telemetry_table(telemetry_info: SystemTelemetry, width: int) -> Table:
    table: Table = Table(width=width, show_lines=True).grid(padding=(0, 2), expand=False)
    table.title = "TELEMETRY DATA"
    table.add_column(justify="left", style="")
    table.add_column(justify="right")

    telemetry_data: dict[str,Any] = asdict(telemetry_info)

    for system_header, values in TelemetryConfig.FIELDS.items():
        if system_header not in telemetry_data:
            continue

        raw_telemetry_value: Any = telemetry_data[system_header]
        function: Callable[[Any], str] = TelemetryFormatter.TELEMETRY_FORMATTERS.get(system_header, str)

        value: str = function(raw_telemetry_value)
        user_header = values["label"]
        table.add_row(user_header + ":", value)

    return table