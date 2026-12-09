import threading
from collections.abc import Callable
from threading import Thread

from rich.console import Group
from rich.panel import Panel
from rich.text import Text

from src.ui.components.dynamic_renderable import DynamicRenderable
from src.ui.input.input_processor import InputProcessor


class InputDisplay(DynamicRenderable):
    def __init__(self, commands_update_function: Callable[[str | None], None]):
        super().__init__()
        self.current_ui_component: Group = self.inputs_display

        self.input_thread_is_running = True
        self.input_thread: Thread | None = None
        self.input_processor: InputProcessor = InputProcessor(commands_update_function)

        self.refresh()

    @property
    def inputs_display(self):
        return self.current_ui_component

    @inputs_display.setter
    def inputs_display(self, value: Group):
        self.current_ui_component = value

    def start(self) -> None:
        self.input_thread: Thread = threading.Thread(
            target=self.input_processor.update_string,
            daemon=True,
            name="input"
        )

        assert self.input_thread is not None
        self.input_thread.start()

    def stop(self) -> None:
        self.input_thread_is_running = False

        if self.input_thread:
            self.input_thread.join()

    def refresh(self) -> None:
        self.inputs_display = Group(
            Panel(
                Text(
                    text=self.input_processor.current_string
                ),
            border_style="#FFFFFF", height=3
            )
        ) # TODO: Magic numberWh