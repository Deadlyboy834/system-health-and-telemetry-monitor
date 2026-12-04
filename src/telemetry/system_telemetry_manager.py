import platform
import socket
import time
from dataclasses import dataclass, field, asdict
from datetime import timedelta, datetime
from typing import Any, Callable
from venv import logger

from src.config import TelemetryConfig
from src.telemetry.system_health_classifier import classify, get_raw_status_number
from src.utils.file_io import update_logs

import psutil
from psutil._ntuples import svmem

@dataclass
class SystemTelemetry:
    cpu_usage_percentage: float | int = field(init=False)
    ram_usage_percentage: float | int = field(init=False)
    disk_usage_percentage: float | int = field(init=False)
    system_uptime: timedelta = field(init=False)
    system_host_name: str = field(init=False)
    system_os: str = field(init=False)
    num_cpu_cores: int = field(init=False)
    total_ram: float | int = field(init=False)
    disk_capacity: float | int = field(init=False)
    status_number: float | int = field(init=False)
    system_status: str = field(init=False)
    timestamp: datetime | None = field(init=False)

    from src.utils.file_io import initialize_logs_headers
    initialize_logs_headers(TelemetryConfig.LOGS_HEADERS)


class SystemTelemetryManager:
    def __init__(self):
        self.current_system_telemetry: SystemTelemetry | None = None

    def update_telemetry(self):
        self.current_system_telemetry = self.get_updated_telemetry()
        self.log_telemetry()

    def get_current_system_telemetry(self) -> SystemTelemetry:
        if self.current_system_telemetry is None:
            self.current_system_telemetry = self.get_updated_telemetry()
        else:
            self.current_system_telemetry = self.get_updated_telemetry()
            # NOTE: Remove this & use Scheduler to update telemetry in the future

        assert self.current_system_telemetry
        return self.current_system_telemetry

    @staticmethod
    def get_updated_telemetry() -> SystemTelemetry:
        def get_disk_usage_info() -> tuple[float | int, int]:
            total_bytes: int = 0
            used_bytes: int = 0

            for partition in psutil.disk_partitions():
                if partition.fstype:
                    usage = psutil.disk_usage(partition.mountpoint)
                    total_bytes += usage.total
                    used_bytes += usage.used

            return (used_bytes / total_bytes) * 100, total_bytes
        def get_system_uptime() -> timedelta:
            boot_timestamp: float | int = psutil.boot_time()
            uptime_seconds: float | int = time.time() - boot_timestamp

            return timedelta(seconds=int(uptime_seconds))

        def safe_get(function: Callable[..., Any], *args: Any, **kwargs: Any) -> Any:
            try:
                return function(*args, **kwargs)
            except Exception as error:
                logger.warning("Failed to execute %s: %s", function.__name__, error)
                return None

        telemetry_data: SystemTelemetry = SystemTelemetry()
        virtual_memory: svmem = psutil.virtual_memory()
        disk_usage_info: tuple[float | int, int] = get_disk_usage_info()

        telemetry_data.cpu_usage_percentage = safe_get(
            psutil.cpu_percent,
            TelemetryConfig.DATA_REFRESH_RATE
        )
        telemetry_data.ram_usage_percentage = safe_get(lambda: virtual_memory.percent)
        telemetry_data.disk_usage_percentage = safe_get(lambda: disk_usage_info[0])
        telemetry_data.system_uptime = safe_get(get_system_uptime)
        telemetry_data.system_host_name = safe_get(socket.gethostname)
        telemetry_data.system_os = safe_get(platform.system)
        telemetry_data.num_cpu_cores = safe_get(psutil.cpu_count) or -1
        telemetry_data.total_ram = safe_get(lambda: virtual_memory.total)
        telemetry_data.disk_capacity = safe_get(lambda: disk_usage_info[1])

        telemetry_data.status_number = safe_get(
            get_raw_status_number,
            telemetry_data.cpu_usage_percentage,
            telemetry_data.ram_usage_percentage,
            telemetry_data.disk_usage_percentage
        )

        telemetry_data.system_status = safe_get(
            classify,
            telemetry_data.status_number
        )

        telemetry_data.timestamp = safe_get(datetime.now)

        return telemetry_data

    def log_telemetry(self) -> None:
        if self.current_system_telemetry is None:
            return

        data = asdict(self.current_system_telemetry)
        headers = list(TelemetryConfig.LOGS_HEADERS)

        new_log_entry = {
            key: value
            for key, value in data.items()
            if key in headers
        }

        update_logs(new_log_entry, headers=headers)