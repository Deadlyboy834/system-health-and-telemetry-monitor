import threading
import time
from queue import Queue
from threading import Thread

from rich.console import Group
from rich.live import Live
from rich.table import Table

from src.config import TelemetryConfig
from src.ui.cli import CommandDisplay
from ui.cli import get_telemetry_table, cli_thread, cli_output
from src.telemetry.system_telemetry_manager import SystemTelemetry, get_updated_telemetry, log_telemetry

command_queue: Queue = Queue()

def main():
    input_thread: Thread = threading.Thread(
        target=cli_thread,
        args=(command_queue,),
        daemon=True
    )

    input_thread.start()

    telemetry_data: SystemTelemetry = SystemTelemetry()
    telemetry_data = get_updated_telemetry(telemetry_data)
    telemetry_table: Table = get_telemetry_table(telemetry_data, width=52)
    log_telemetry(telemetry_data)
    # TODO: Remove hard-coded TELEMETRY_DICT
    commands_display: Group = CommandDisplay.get_commands_list(TelemetryConfig.TELEMETRY_DICT)

    with Live(cli_output(telemetry_table, commands_display), refresh_per_second=TelemetryConfig.UI_REFRESH_FREQUENCY) as live:
        while True:
            telemetry_data = get_updated_telemetry(telemetry_data)
            log_telemetry(telemetry_data)
            telemetry_table = get_telemetry_table(telemetry_data, width=52)
            commands_display = CommandDisplay.get_commands_list(TelemetryConfig.TELEMETRY_DICT)
            live.update(cli_output(telemetry_table, commands_display))

            time.sleep(TelemetryConfig.UPDATE_FREQUENCY)

if __name__ == "__main__":
    main()