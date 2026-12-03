from src.ui.keyboard_input import KeyboardInput

def main():
    input_thread: KeyboardInput = KeyboardInput()
    input_thread.start()

if __name__ == "__main__":
    main()