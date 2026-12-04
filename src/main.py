from time import sleep

from rich.live import Live

from src.config import TelemetryConfig
from src.telemetry.system_telemetry_manager import TelemetryManager
from src.telemetry.system_telemetry_scheduler import TelemetryScheduler
from src.ui.components.telemetry_table import TelemetryTable
from src.ui.input.keyboard_input import KeyboardInput
from src.ui.ui_manager import UIManager


def main():
    app = Application()
    app.start()


class Application:
    def __init__(self):
        self.input_thread: KeyboardInput = KeyboardInput()
        self.telemetry_manager: TelemetryManager = TelemetryManager()
        self.scheduler: TelemetryScheduler = TelemetryScheduler(self.telemetry_manager)
        self.telemetry_table: TelemetryTable = TelemetryTable()
        self.ui_manager: UIManager = UIManager(telemetry_table=self.telemetry_table)

    def start(self):
        self.input_thread.start()
        self.scheduler.start()

        with Live(self.ui_manager.ui_screen, refresh_per_second=TelemetryConfig.UI_REFRESH_RATE):
            while True:
                self.ui_manager.update_ui()
                sleep(TelemetryConfig.UI_REFRESH_RATE / 10)

if __name__ == "__main__":
    main()