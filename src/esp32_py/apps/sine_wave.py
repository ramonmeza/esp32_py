import math
import sys

from machine import ADC, Pin

from button import Button
from mplogging import logger
from oled import OLED




def main() -> None:
    with OLED() as oled:
        
        button = Button(pin=4)

        SINE_TABLE = [
            int((math.sin(2 * math.pi * x / oled.width) * (oled.height / 2 - 1)) + oled.height / 2)
            for x in range(oled.width)
        ]
        freq = 2
        phase = 0

        is_running: bool = True
        while is_running:
            try:
                if button.just_pressed():
                    is_running = False
                    break

                phase = (phase + 1) % oled.width

                # render                
                oled.clear_background()
                for x in range(oled.width):
                    y = (SINE_TABLE[(x * freq + phase) % oled.width])
                    oled.draw_pixel(x, y)
                oled.draw_text("Press button to quit.", 0, 0)
                oled.display()
            except KeyboardInterrupt:
                logger.info("User requested application close")
                is_running = False


if __name__ == "__main__":
    sys.exit(main())
