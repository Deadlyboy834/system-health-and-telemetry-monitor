from rich.console import Group
from rich.layout import Layout
from rich.panel import Panel
from rich.text import Text

from src.ui.components.commands_display import CommandDisplay
from src.ui.components.input_display import InputDisplay
from src.ui.components.telemetry_table import TelemetryTable


class UIManager:
    def __init__(
            self,
            telemetry_table: TelemetryTable,
            commands_display: CommandDisplay,
            inputs_display: InputDisplay
    ) -> None:
        self.telemetry_table: TelemetryTable = telemetry_table
        self.commands_display: CommandDisplay = commands_display
        self.inputs_display: InputDisplay = inputs_display

        self.ui_screen: Layout = Layout()
        self.ui_screen.split_row(
            Layout(name="telemetry", size=63),
            Layout(name="cli", size=52)
        )

        self.ui_screen["cli"].split_column(
            Layout(name="commands", size=21),
            Layout(name="inputs", size=3)
        )

        self.ui_screen["telemetry"].update(self.telemetry_table)
        self.ui_screen["cli"]["commands"].update(self.commands_display)
        self.ui_screen["cli"]["inputs"].update(self.inputs_display)

    def update_ui(self) -> None:
        self.telemetry_table.refresh()
        self.commands_display.refresh()
        self.inputs_display.refresh()

def get_input_display(last_text: str, has_blinked: bool) -> Group:
    output: str = "> " + last_text

    if not has_blinked:
        output += "█"

    return Group(Panel(Text(output), border_style="#FFFFFF"))