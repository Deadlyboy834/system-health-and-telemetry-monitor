from dataclasses import asdict
from datetime import timedelta
from typing import Callable, Any

from rich import box
from rich.table import Table

from src.config import TelemetryConfig
from src.telemetry.system_telemetry_manager import TelemetryStructure, TelemetryManager
from src.ui.components.DynamicRenderable import DynamicRenderable


class TelemetryTable(DynamicRenderable):

    def __init__(self, telemetry_manager):
        super().__init__()

        self.current_ui_component: Table | None = None
        self.telemetry_manager: TelemetryManager = telemetry_manager
        self.telemetry_table: Table | None = None
        self.width: int = 60

        self.TELEMETRY_FORMATTERS: dict[str, Callable[[Any], str]] = {
            "cpu_usage_percentage": self.format_percentage,
            "ram_usage_percentage": self.format_percentage,
            "disk_usage_percentage": self.format_percentage,
            "total_ram": self.format_bytes,
            "disk_capacity": self.format_bytes,
            "status_number": self.format_status_number,
            "system_uptime": self.format_uptime,
        }

    @property
    def telemetry_table(self) -> Table | None:
        return self.current_ui_component

    @telemetry_table.setter
    def telemetry_table(self, value: Table | None) -> None:
        self.current_ui_component = value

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

    def update_telemetry_table(self, telemetry_info: TelemetryStructure) -> None:
        table: Table = Table(
            box=box.ROUNDED,
            title="Telemetry Data",
            width=self.width,
            show_lines=True,
            show_header=False,
            padding=(0, 2),
            expand=False
        )

        table.add_column(justify="left")
        table.add_column(justify="right")

        telemetry_data: dict[str, Any] = asdict(telemetry_info)

        for system_header, values in TelemetryConfig.FIELDS.items():
            if system_header not in telemetry_data:
                continue

            # TODO: Check if users should see it
            raw_telemetry_value: Any = telemetry_data[system_header]

            formatter: Callable[[Any], str] = (
                self.TELEMETRY_FORMATTERS.get(system_header, str)
            )

            value: str = formatter(raw_telemetry_value)
            user_header: str = values["label"]

            table.add_row(user_header + ":", value)

        self.telemetry_table = table

    def refresh(self):
        current_telemetry = self.telemetry_manager.get_current_system_telemetry()

        self.update_telemetry_table(current_telemetry)