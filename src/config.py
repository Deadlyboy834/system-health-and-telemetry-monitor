from typing import Final, Any, TypedDict
from src.utils.file_io import get_config

CONFIG_DICT: dict[str, Any] = get_config()

class TelemetryConfig:
    TELEMETRY_DICT: Final[dict[str, Any]] = CONFIG_DICT["telemetry"]

    DATA_REFRESH_RATE: Final[float | int] = TELEMETRY_DICT["update_frequency"]        # seconds
    UI_REFRESH_RATE: Final[float | int] = TELEMETRY_DICT["ui_refresh_frequency"]   # refreshes per second
    CURSOR_REFRESH_RATE: Final[float | int] = CONFIG_DICT["input"]["cursor_refresh_rate"]

    class HeaderConfig(TypedDict):
        label: str
        log: bool
        user: bool

    FIELDS: Final[dict[str, HeaderConfig]] = TELEMETRY_DICT["fields"]
    SYSTEM_HEADERS: Final[list[str]] = list[str](FIELDS.keys())

    USER_FRIENDLY_HEADERS: Final[list[str]] = [
        field["label"]
        for field in FIELDS.values()
        if field["user"]
    ]

    USER_DISPLAY_HEADERS: Final[dict[str, Any]] = {
        key: value
        for key, value in FIELDS.items()
        if value["user"]
    }

    LOGS_HEADERS: Final[list[str]] = [
        key
        for key, field in FIELDS.items()
        if field["log"]
    ]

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
        "cursor_refresh_rate": "Cursor Refresh Frequency",
        "fields": "Telemetry Fields",

        "label": "Display Name",
        "log": "Log to CSV",
        "user": "Display in Telemetry",
    }

    CONFIG_LABELS.update({
        key: field["label"]
        for key, field in FIELDS.items()
    })

    NO_NAVIGATION = "~~~"

class ResourceUsageLevels:
    USAGE_LEVELS_DICT: Final[dict[str, str]] = CONFIG_DICT["resource_usage_levels"]

    NORMAL: Final[str] = USAGE_LEVELS_DICT["normal"]
    WARNING: Final[str] = USAGE_LEVELS_DICT["warning"]
    CRITICAL: Final[str] = USAGE_LEVELS_DICT["critical"]

class WarningThresholds:
    WARNING_THRESHOLDS_DICT: Final[dict[str, int]] = CONFIG_DICT["warning_thresholds"]

    NORMAL: Final[int] = WARNING_THRESHOLDS_DICT["normal"]
    WARNING: Final[int] = WARNING_THRESHOLDS_DICT["warning"]
    CRITICAL: Final[int] = WARNING_THRESHOLDS_DICT["critical"]