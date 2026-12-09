from dataclasses import asdict
from datetime import timedelta
from enum import Enum
from typing import Callable, Any

from rich import box
from rich.table import Table

from src.config import TelemetryConfig
from src.telemetry.system_telemetry_manager import TelemetryStructure, TelemetryManager
from src.ui.components.dynamic_renderable import DynamicRenderable


class TelemetryTable(DynamicRenderable):

    class Formatter:

        @staticmethod
        def format_cpu_usage_percentage(value: float | int) -> str:
            return f"{value:.2f}%"

        @staticmethod
        def format_ram_usage_percentage(value: float | int) -> str:
            return f"{value:.2f}%"

        @staticmethod
        def format_disk_usage_percentage(value: float | int) -> str:
            return f"{value:.2f}%"

        @staticmethod
        def format_system_uptime(value: timedelta) -> str:
            return str(value)

        @staticmethod
        def format_system_host_name(value: str) -> str:
            return str(value)

        @staticmethod
        def format_system_os(value: str) -> str:
            return str(value)

        @staticmethod
        def format_num_cpu_cores(value: int) -> str:
            return str(value)

        @staticmethod
        def format_total_ram(value: int) -> str:
            return f"{value} bytes"

        @staticmethod
        def format_disk_capacity(value: int) -> str:
            return f"{value} bytes"

        @staticmethod
        def format_status_number(value: float | int) -> str:
            return f"{value:.2f}"

        @staticmethod
        def format_system_status(value: Any) -> str:
            return str(value.value) if isinstance(value, Enum) else str(value)

        @staticmethod
        def format_timestamp(value: Any) -> str:
            return str(value)

    def __init__(self, telemetry_manager: TelemetryManager):
        super().__init__()

        self.current_ui_component: Table | None = None
        self.telemetry_manager: TelemetryManager = telemetry_manager
        self.width: int = 60

        self.telemetry_formatters: dict[str, Callable[[Any], str]] = {
            "cpu_usage_percentage": self.Formatter.format_cpu_usage_percentage,
            "ram_usage_percentage": self.Formatter.format_ram_usage_percentage,
            "disk_usage_percentage": self.Formatter.format_disk_usage_percentage,
            "system_uptime": self.Formatter.format_system_uptime,
            "system_host_name": self.Formatter.format_system_host_name,
            "system_os": self.Formatter.format_system_os,
            "num_cpu_cores": self.Formatter.format_num_cpu_cores,
            "total_ram": self.Formatter.format_total_ram,
            "disk_capacity": self.Formatter.format_disk_capacity,
            "status_number": self.Formatter.format_status_number,
            "system_status": self.Formatter.format_system_status,
            "timestamp": self.Formatter.format_timestamp
        }

    @property
    def telemetry_table(self) -> Table | None:
        return self.current_ui_component

    @telemetry_table.setter
    def telemetry_table(self, value: Table | None) -> None:
        self.current_ui_component = value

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

        for user_display_header, values in TelemetryConfig.USER_DISPLAY_HEADERS.items():
            if user_display_header not in telemetry_data or not values["user"]:
                continue

            raw_value: Any = telemetry_data[user_display_header]

            formatter = self.telemetry_formatters.get(user_display_header, str)
            value: str = formatter(raw_value)

            user_header: str = values["label"]
            table.add_row(user_header + ":", value)

        self.telemetry_table = table

    def refresh(self) -> None:
        current_telemetry = self.telemetry_manager.get_current_system_telemetry()
        self.update_telemetry_table(current_telemetry)