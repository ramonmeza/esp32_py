import sys
import time

from mplogging import logger
from oled import OLED


def main() -> None:
    with OLED() as oled:
        states = [
            "Hello, world!",
            "I'm Ramon.",
            "I'm pretty ok at\nprogramming."
        ]

        current_state: int = 0
        state_counter: int = 0
        state_switch_after_ms: int = 5000
        last_tick: int = time.ticks_ms()
        is_running: bool = True
        while is_running:
            try:
                # calculate delta time
                current_tick = time.ticks_ms()
                dt: int = time.ticks_diff(current_tick, last_tick)
                last_tick = current_tick
                state_counter += dt
                if state_counter > state_switch_after_ms:
                    state_counter = 0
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
