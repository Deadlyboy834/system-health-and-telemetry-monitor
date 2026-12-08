from enum import Enum
from typing import Any

from rich.align import Align
from rich.console import Group
from rich.panel import Panel
from rich.text import Text

from src.config import CONFIG_DICT
from src.ui.components.DynamicRenderable import DynamicRenderable


class CommandDisplay(DynamicRenderable):

    # TODO: Use labels from users instead
    CONFIG_LABELS = {
        "main": "Main",

        "warning_thresholds": "Warning Thresholds",
        "resource_usage_levels": "Resource Usage Levels",
        "input": "Input Settings",

        "normal": "Normal",
        "warning": "Warning",
        "critical": "Critical",

        "telemetry": "Telemetry Settings",
        "update_frequency": "Data Collection Frequency",
        "ui_refresh_frequency": "UI Refresh Frequency",
        "fields": "Telemetry Fields",

        "cpu_usage_percentage": "Processor Usage",
        "ram_usage_percentage": "Memory Usage",
        "disk_usage_percentage": "Disk Usage",
        "system_uptime": "System Uptime",
        "system_host_name": "Hostname",
        "system_os": "Operating System",
        "num_cpu_cores": "CPU Cores",
        "total_ram": "Total RAM",
        "disk_capacity": "Disk Capacity",
        "status_number": "Status Number",
        "system_status": "System Status",
        "timestamp": "Timestamp",

        "label": "Display Name",
        "log": "Log to CSV",
        "user": "Display in Telemetry",
    }

    NO_NAVIGATION = "~~~"

    def __init__(self):
        super().__init__()
        self.current_ui_component: Group = self.commands_display

        self.current_path: list[str] = ["warning_thresholds", "normal"]
        self.current_dict: dict[str, Any]

        self.update_raw_dict()
        self.update_commands_display()

    @property
    def commands_display(self) -> Group:
        return self.current_ui_component

    @commands_display.setter
    def commands_display(self, value: Group) -> None:
        self.current_ui_component = value

    def navigate(self, entry: str | None = NO_NAVIGATION) -> None:
        if entry == self.NO_NAVIGATION:
            return
        elif entry is None:
            if self.current_path:
                self.current_path.pop()
        else:
            self.current_path.append(entry)

    def update_raw_dict(self) -> None:
        section: dict[str, Any] = CONFIG_DICT

        for key in self.current_path:
            section = section[key]

        self.current_dict = section

    def update_commands_display(self) -> None:
       commands_list: Text = Text(justify="left")
       keys: list[str] = [
           key for key in self.current_dict.keys()
           if key != "log_initialized"
       ]

       for index, raw_label in enumerate[str](keys, start=0):
           commands_list.append(f"{index + 1}. {CommandDisplay.CONFIG_LABELS[raw_label]}\n")

       output_panel: Panel = Panel(commands_list, border_style="#FFFFFF", height=20)
       title: Align = Align.center(Text(text="Commands List", style="table.title"))
       self.commands_display = Group(title, output_panel)

    def refresh(self, entry: str | None = NO_NAVIGATION) -> None:
        self.navigate(entry)
        self.update_raw_dict()
        self.update_commands_display()

class Screens:
    MAIN = ("main",)

    class Main(Enum):
        HELP = ("help",)
        WARNING_THRESHOLDS = ("warning_thresholds",)
        RESOURCE_USAGE_LEVELS = ("resource_usage_levels",)
        TELEMETRY = ("telemetry",)

    class WarningThresholds(Enum):
        NORMAL = ("warning_thresholds", "normal")
        WARNING = ("warning_thresholds", "warning")
        CRITICAL = ("warning_thresholds", "critical")

    class ResourceUsageLevels(Enum):
        NORMAL = ("resource_usage_levels", "normal")
        WARNING = ("resource_usage_levels", "warning")
        CRITICAL = ("resource_usage_levels", "critical")

    class Telemetry(Enum):
        UPDATE_FREQUENCY = ("telemetry", "update_frequency")
        UI_REFRESH_FREQUENCY = ("telemetry", "ui_refresh_frequency")
        FIELDS = ("telemetry", "fields")

    class Fields(Enum):
        CPU_USAGE_PERCENTAGE = ("telemetry", "fields", "cpu_usage_percentage")
        RAM_USAGE_PERCENTAGE = ("telemetry", "fields", "ram_usage_percentage")
        DISK_USAGE_PERCENTAGE = ("telemetry", "fields", "disk_usage_percentage")
        SYSTEM_UPTIME = ("telemetry", "fields", "system_uptime")
        SYSTEM_HOST_NAME = ("telemetry", "fields", "system_host_name")
        SYSTEM_OS = ("telemetry", "fields", "system_os")
        NUM_CPU_CORES = ("telemetry", "fields", "num_cpu_cores")
        TOTAL_RAM = ("telemetry", "fields", "total_ram")
        DISK_CAPACITY = ("telemetry", "fields", "disk_capacity")
        STATUS_NUMBER = ("telemetry", "fields", "status_number")
        SYSTEM_STATUS = ("telemetry", "fields", "system_status")
        TIMESTAMP = ("telemetry", "fields", "timestamp")