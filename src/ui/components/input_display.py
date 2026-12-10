from typing import Callable

from rich.console import Group
from rich.panel import Panel
from rich.text import Text

from src.ui.components.dynamic_renderable import DynamicRenderable


class InputDisplay(DynamicRenderable):
    def __init__(self, get_current_string_method: Callable[[], str]):
        super().__init__()
        self.current_ui_component: Group = self.inputs_display
        self.get_current_string_method: Callable[[], str] = get_current_string_method

        self.refresh()

    @property
    def inputs_display(self):
        return self.current_ui_component

    @inputs_display.setter
    def inputs_display(self, value: Group):
        self.current_ui_component = value

    def refresh(self) -> None:
        self.inputs_display = Group(
            Panel(
                Text(
                    text=self.get_current_string_method()
                ),
            border_style="#FFFFFF", height=3
            )
        ) # TODO: Magic number