import threading
from queue import Queue, Empty
from threading import Thread

import msvcrt


class KeyboardInput:
    def __init__(self) -> None:
        self.inputs_stream: Queue = Queue()

    def capture_keyboard_input(self) -> None:
        self.inputs_stream.put(msvcrt.getch())

    def get_keyboard_input(self) -> str | None:
        try:
            return self.inputs_stream.get_nowait().decode()
        except Empty:
            return None