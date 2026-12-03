import time

from src.ui.input.keyboard_input import KeyboardInput

def main():
    input_thread: KeyboardInput = KeyboardInput()
    input_thread.start()

    while True:
        time.sleep(1)

if __name__ == "__main__":
    main()