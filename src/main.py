from time import sleep

from rich.live import Live

from src.config import TelemetryConfig
from src.ui.components.telemetry_table import TelemetryTable
from src.ui.input.keyboard_input import KeyboardInput
from src.ui.ui_manager import UIManager


def main():
    input_thread: KeyboardInput = KeyboardInput()
    input_thread.start()

    telemetry_table: TelemetryTable = TelemetryTable()

    ui_manager: UIManager = UIManager(telemetry_table=telemetry_table)

    with Live(ui_manager.ui_screen, refresh_per_second=TelemetryConfig.UI_REFRESH_RATE):
        while True:
            ui_manager.update_ui()
            sleep(TelemetryConfig.UI_REFRESH_RATE / 10)

if __name__ == "__main__":
    main()