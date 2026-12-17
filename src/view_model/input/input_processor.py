import sys
import threading
from collections.abc import Callable
from threading import Thread, Event
from typing import Any

from src.view_model.input.keyboard_input import KeyboardInput


class InputProcessor:
    def __init__(
            self,
            update_commands_function: Callable[[str | None], None],
            is_at_root: Callable[[], bool],
            update_config: Callable[[Any], None],
            shutdown_event: Event
    ):
        self.input_thread: Thread
        self.input_thread_is_running: bool

        self.keyboard_input: KeyboardInput = KeyboardInput()

        self.current_input: str = ""
        self.current_string: str = "> "
        self.cached_char: str = ""

        self.update_commands = update_commands_function
        self.is_at_root = is_at_root
        self.update_config = update_config

        self.shutdown_event = shutdown_event

    def update_string(self):
        def update_current_input() -> None:
            user_input: str | None = self.keyboard_input.get_keyboard_input()
            self.current_input = user_input if user_input is not None else ""

        def normalize_input(string: str) -> str | None:
            string = string[2:].strip()
            return None if string == "" else string

        while True:
            self.keyboard_input.capture_keyboard_input()
            update_current_input()
            current_string_length = len(self.current_string)
            normalized_string: str | None = normalize_input(self.current_string)

            if normalized_string == "exit":
                self.shutdown_event.set()
            elif self.current_input == "\r":
                if not self.is_at_root() or normalized_string is None:
                    self.update_commands(normalize_input(self.current_string))
                else:
                    self.update_config(normalized_string)
                    self.update_commands(None)

                self.current_string = "> "
            elif self.current_input == "\x08":
                self.current_string = self.current_string[:-1] if self.current_string != "> " else self.current_string
            elif current_string_length <= 47: # Magic Number
                self.current_string += self.current_input

            self.current_input = ""

    def get_current_string(self) -> str:
        return self.current_string

    def start(self) -> None:
        self.input_thread_is_running = True

        self.input_thread: Thread = threading.Thread(
            target=self.update_string,
            daemon=True,
            name="input"
        )

        self.input_thread.start()

    @staticmethod
    def stop() -> None:
        sys.exit()