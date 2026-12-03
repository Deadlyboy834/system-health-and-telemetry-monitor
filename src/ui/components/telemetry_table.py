from dataclasses import asdict
from datetime import timedelta
from typing import Callable, Any

from rich import box
from rich.table import Table

from src.config import TelemetryConfig
from src.telemetry import system_telemetry_manager
from src.telemetry.system_telemetry_manager import SystemTelemetry


class TelemetryTable:
    def __init__(self):
        self.telemetry_table: Table | None = None
        self.width: int = 52
        self.TELEMETRY_FORMATTERS: dict[str, Callable] = {
        "cpu_usage_percentage": self.format_percentage,
        "ram_usage_percentage": self.format_percentage,
        "disk_usage_percentage": self.format_percentage,
        "total_ram": self.format_bytes,
        "disk_capacity": self.format_bytes,
        "status_number": self.format_status_number,
        "system_uptime": self.format_uptime,
        }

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

    def update_telemetry_table(self, telemetry_info: SystemTelemetry):
        if self.telemetry_table is None:
            self.telemetry_table: Table = Table(
                box=box.ROUNDED,
                title="Telemetry Data",
                width=self.width,
                show_lines=True,
                show_header=False,
                padding=(0, 2),
                expand=False
            )

        assert self.telemetry_table is not None
        self.telemetry_table.add_column(justify="left")
        self.telemetry_table.add_column(justify="right")

        telemetry_data: dict[str,Any] = asdict(telemetry_info)

        for system_header, values in TelemetryConfig.FIELDS.items():
            if system_header not in telemetry_data:
                continue

            raw_telemetry_value: Any = telemetry_data[system_header]
            function: Callable[[Any], str] = self.TELEMETRY_FORMATTERS.get(system_header, str)

            value: str = function(raw_telemetry_value)
            user_header = values["label"]
            self.telemetry_table.add_row(user_header + ":", value)

    def get_telemetry_table(self) -> Table:
        if self.telemetry_table is None:
            self.update_telemetry_table(TelemetryTable.get_telemetry_info())

        assert self.telemetry_table is not None
        return self.telemetry_table

    @staticmethod
    def get_telemetry_info() -> SystemTelemetry:
        return system_telemetry_manager.get_updated_telemetry()