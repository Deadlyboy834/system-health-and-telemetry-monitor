from threading import Event

from time import sleep

from rich.live import Live

from src.view_model.command_processor import CommandProcessor
from src.config import CONFIG_DICT
from src.view_model.input.input_processor import InputProcessor
from src.telemetry.system_telemetry_manager import TelemetryManager
from src.telemetry.system_telemetry_scheduler import TelemetryScheduler
from src.ui.components.commands_display import CommandDisplay
from src.ui.components.input_display import InputDisplay
from src.ui.components.telemetry_table import TelemetryTable
from src.ui.ui_manager import UIManager
from src.utils.file_io import update_config


def main() -> None:
    app = Application()
    app.start()


class Application:
    def __init__(self) -> None:
        self.telemetry_manager: TelemetryManager = TelemetryManager()
        self.scheduler: TelemetryScheduler = TelemetryScheduler(self.telemetry_manager)
        self.shutdown_event: Event = Event()

        self.commands_processor: CommandProcessor = CommandProcessor()
        self.inputs_processor: InputProcessor = InputProcessor(
            self.commands_processor.navigate,
            self.commands_processor.is_at_root,
            self.commands_processor.update_config,
            self.shutdown_event
        )

        self.telemetry_table: TelemetryTable = TelemetryTable(self.telemetry_manager)
        self.commands_display: CommandDisplay = CommandDisplay(
            self.commands_processor.get_lastest_path_entry,
            self.commands_processor.get_current_dict,
            self.commands_processor.update_raw_dict
        )
        self.input_display: InputDisplay = InputDisplay(self.inputs_processor.get_current_string)

        self.ui_manager: UIManager = UIManager(
            telemetry_table=self.telemetry_table,
            commands_display=self.commands_display,
            inputs_display=self.input_display
        )

    def start(self) -> None:
        self.scheduler.start()
        self.inputs_processor.start()

        with Live(
            self.ui_manager.ui_screen,
            refresh_per_second=CONFIG_DICT["telemetry"]["ui_refresh_frequency"]
        ):
            try:
                while not self.shutdown_event.is_set():
                    self.ui_manager.update_ui()
                    sleep(0.1)
            finally:
                update_config(CONFIG_DICT)
                self.inputs_processor.stop()
                self.scheduler.stop()
                raise SystemExit(0)

if __name__ == "__main__":
    main()