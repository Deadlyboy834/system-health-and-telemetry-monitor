from dataclasses import asdict
from datetime import timedelta
from enum import Enum
from queue import Queue
from typing import Any, Callable

from rich import box
from rich.align import Align
from rich.console import Group
from rich.layout import Layout
from rich.padding import Padding
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from src.telemetry.system_telemetry_manager import SystemTelemetry
from src.config import TelemetryConfig, CONFIG_DICT

def cli_thread(command_queue: Queue) -> None:
    while True:
        pass

blinked: bool = False

def cli_output(telemetry_table: Table, command_list: Group) -> Padding:
    output: Layout = Layout()

    output.split_row(
        Layout(name="telemetry", size=55),
        Layout(name="cli", size=52)
    )

    output["cli"].split_column(
        Layout(name="commands", size=21),
        Layout(name="inputs", size=3)
    )

    output["telemetry"].update(telemetry_table)
    output["cli"]["commands"].update(command_list)
    output["cli"]["inputs"].update(get_input_display("Hello World!", blinked))

    return Padding(output, pad=(2, 0, 0, 30))

class CommandDisplay:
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

    CONFIG_LABELS = {
        "main": "Main",

        "warning_thresholds": "Warning Thresholds",
        "resource_usage_levels": "Resource Usage Levels",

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

    current_screen: tuple[str] = Screens.MAIN

    @staticmethod
    def get_raw_keys(pathing: tuple[str]) -> list[str]:
        section: dict[str, Any] = CONFIG_DICT
        section: dict[str, Any]

        for key in pathing:
            section = section[key]

        return [key for key in section.keys()]

    @staticmethod
    def get_commands_list(configuration_dictionary: dict[str, Any]) -> Group:
       commands_list: Text = Text(justify="left")
       keys: list[str] = [key for key in configuration_dictionary.keys()]

       for index in range(len(configuration_dictionary)):
           raw_label: str = keys[index]

           if raw_label == "logs_initialized":
               continue

           commands_list.append(f"{index + 1}. {CommandDisplay.CONFIG_LABELS[raw_label]}\n")

       output_panel: Panel = Panel(commands_list, border_style="#FFFFFF", height=20)
       title: Align = Align.center(Text(text="Commands List", style="table.title"))
       return Group(title, output_panel)

def get_input_display(last_text: str, has_blinked: bool) -> Group:
    output: str = "> " + last_text

    if not has_blinked:
        output += "█"

    return Group(Panel(Text(output), border_style="#FFFFFF"))