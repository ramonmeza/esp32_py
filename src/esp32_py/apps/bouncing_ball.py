import sys
import time

from mplogging import logger
from oled import OLED


def main() -> None:
    with OLED() as oled:
        radius: int = 4
        x: int = radius + 1
        y: int = radius + 1
        vel_x: int = 1
        vel_y: int = 1

        last_tick: int = time.ticks_ms()
        is_running: bool = True
        while is_running:
            try:
                # calculate delta time
                current_tick = time.ticks_ms()
                dt: int = time.ticks_diff(current_tick, last_tick)
                last_tick = current_tick
                
                # update
                if x > oled.width - radius or x < radius:
                    vel_x *= -1

                if y > oled.height - radius or y < radius:
                    vel_y *= -1

                x += vel_x
                y += vel_y

                # render                
                oled.clear_background()
                oled.draw_circle(
                    radius=radius,
                    x=x,
                    y=y,
                    filled=False
                )
                oled.display()

            except KeyboardInterrupt:
                logger.info("User requested application close")
                is_running = False


if __name__ == "__main__":
    sys.exit(main())
