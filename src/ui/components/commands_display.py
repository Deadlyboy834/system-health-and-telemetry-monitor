from typing import Any

from rich.align import Align
from rich.console import Group
from rich.panel import Panel
from rich.text import Text

from src.config import CONFIG_DICT, TelemetryConfig
from src.ui.components.dynamic_renderable import DynamicRenderable


class CommandDisplay(DynamicRenderable):

    def __init__(self):
        super().__init__()
        self.current_ui_component: Group = self.commands_display

        self.current_path: list[str] = []
        self.current_dict: dict[str, Any] = {}
        self.reverse_labels: dict[str, str] = {
            value: key for key, value in TelemetryConfig.CONFIG_LABELS.items()
        }

    @property
    def commands_display(self) -> Group:
        return self.current_ui_component

    @commands_display.setter
    def commands_display(self, value: Group) -> None:
        self.current_ui_component = value

    def navigate(self, entry: str | None = TelemetryConfig.NO_NAVIGATION) -> None:
        def normalize_entry(new_entry: str | None) -> str | None:
            try:
                if new_entry is None:
                    return None

                return self.reverse_labels[new_entry]
            except KeyError:
                return TelemetryConfig.NO_NAVIGATION

        entry = normalize_entry(entry)

        if entry == TelemetryConfig.NO_NAVIGATION:
            return
        elif entry is None:
            if self.current_path:
                self.current_path.pop()
        else:
            section: dict[str, Any] = CONFIG_DICT

            for key in self.current_path:
                section = section[key]

            if entry in section:
                self.current_path.append(entry)

    def update_raw_dict(self) -> None:
        section: dict[str, Any] = CONFIG_DICT

        for key in self.current_path:
            section = section[key]

        self.current_dict = section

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

        try:
            keys = [
               key for key in self.current_dict.keys()
               if key != "log_initialized"
            ]

            for index, raw_label in enumerate[str](keys, start=0):
               commands_list.append(f"{index + 1}. {TelemetryConfig.CONFIG_LABELS[raw_label]}\n")

        except AttributeError:
            commands_list.append(f"Updating Field \"{TelemetryConfig.CONFIG_LABELS[self.current_path[-1]]}\"\n")
            commands_list.append(f"Current Value: {self.current_dict}\n")
            commands_list.append(f"Type: {type_names[type(self.current_dict)]}\n")
            commands_list.append(f"Enter nothing to cancel\n")

        self.commands_display = Group(title, output_panel)

    def refresh(self) -> None:
        self.update_raw_dict()
        self.update_commands_display()