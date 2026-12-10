from typing import Any, Callable

from rich.align import Align
from rich.console import Group
from rich.panel import Panel
from rich.text import Text

from src.config import TelemetryConfig
from src.ui.components.dynamic_renderable import DynamicRenderable


class CommandDisplay(DynamicRenderable):

    def __init__(
            self,
            get_last_path_entry: Callable[[], str],
            get_current_dict: Callable[[], dict[str, Any]],
            update_dict: Callable[[], None]
    ):
        super().__init__()
        self.current_ui_component: Group = self.commands_display
        self.get_last_path_entry = get_last_path_entry
        self.get_current_dict = get_current_dict
        self.update_dict: Callable[[], None] = update_dict

    @property
    def commands_display(self) -> Group:
        return self.current_ui_component

    @commands_display.setter
    def commands_display(self, value: Group) -> None:
        self.current_ui_component = value

    def update_commands_display(self) -> None:
        # TODO: Move to Config
        type_names = {
            str: "Text",
            int: "Integer",
            float: "Decimal",
            bool: "Boolean",
            dict: "Section",
            list: "List"
        }

        commands_list: Text = Text(justify="left")
        output_panel: Panel = Panel(commands_list, border_style="#FFFFFF", height=20)
        title: Align = Align.center(Text(text="Commands List", style="table.title"))

        current_dict: dict[str, Any] | str = self.get_current_dict()

        try:
            keys = [
               key for key in current_dict.keys()
               if key != "logs_initialized"
            ]

            for index, raw_label in enumerate[str](keys, start=0):
               commands_list.append(f"{index + 1}. {TelemetryConfig.CONFIG_LABELS[raw_label]}\n")

        except AttributeError:
            last_path_entry: str = self.get_last_path_entry()
            commands_list.append(f"Updating Field \"{TelemetryConfig.CONFIG_LABELS[last_path_entry]}\"\n")
            commands_list.append(f"Current Value: {current_dict}\n")
            commands_list.append(f"Type: {type_names[type(current_dict)]}\n")
            commands_list.append(f"Enter nothing to cancel\n")

        self.commands_display = Group(title, output_panel)

    def refresh(self) -> None:
        self.update_dict()
        self.update_commands_display()