from collections.abc import Callable

from src.ui.input.keyboard_input import KeyboardInput


class InputProcessor:
    def __init__(self, update_commands_function: Callable[[str | None], None]):
        self.keyboard_input: KeyboardInput = KeyboardInput()

        self.current_input: str = ""
        self.current_string: str = "> "
        self.cached_char: str = ""

        self.update_commands = update_commands_function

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

            if self.current_input == "\r":
                self.update_commands(normalize_input(self.current_string))
                self.current_string = "> "
            elif self.current_input == "\x08":
                self.current_string = self.current_string[:-1] if self.current_string != "> " else self.current_string
            elif current_string_length <= 47: # Magic Number
                self.current_string += self.current_input

            self.current_input = ""