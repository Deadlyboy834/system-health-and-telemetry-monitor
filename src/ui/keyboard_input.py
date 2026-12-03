import threading
from queue import Queue, Empty
from threading import Thread

import msvcrt
from time import sleep


class KeyboardInput:
    def __init__(self) -> None:
        self.running = True
        self.thread: Thread | None = None
        self.inputs_stream: Queue = Queue()

    def start(self) -> None:
        self.thread: Thread = threading.Thread(
            target=self.capture_keyboard_input,
            daemon=True
        )

        assert self.thread is not None
        self.thread.start()

    def stop(self) -> None:
        self.running = False

        if self.thread:
            self.thread.join()

    def capture_keyboard_input(self) -> None:
        while self.running:
            self.inputs_stream.put(msvcrt.getch())

    def get_keyboard_input(self) -> str | None:
        try:
            return self.inputs_stream.get_nowait().decode()
        except Empty:
            return None