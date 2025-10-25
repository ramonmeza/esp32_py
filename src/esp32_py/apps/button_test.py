import sys

from button import Button
from mplogging import logger
from oled import OLED


def main() -> None:
    with OLED() as oled:
        states = [
            "Hello, world!",
            "Did you just\nclick a button?",
            "Sweet! It\'s\nworking!",
            "Now I need\nto figure out\ntext-wrapping..."
        ]
        button = Button(pin=4)
        current_state: int = 0
        is_running: bool = True
        while is_running:
            try:
                if button.just_pressed():
                    current_state += 1
                    current_state %= len(states)

                oled.clear_background()
                lines = states[current_state].splitlines()
                cur_y = 0
                for line in lines:
                    oled.draw_text(line, 0, cur_y)
                    cur_y += 10
                oled.display()

            except KeyboardInterrupt:
                logger.info("User requested application close")
                is_running = False


if __name__ == "__main__":
    sys.exit(main())
