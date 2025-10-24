import sys
import time

from mplogging import logger
from ofb_image import OFBImage
from oled import OLED, OLEDTexture, Rect


SPRITE_PATH: str = r"assets/cat.ofb"
SPRITE_WIDTH: int = 40
SPRITE_HEIGHT: int = 40
ANIM_FRAME_DURATION_MS: int = 100
ANIM_NUM_FRAMES: int = 8


def main() -> None:
    with OLED() as oled:
        image: OFBImage = OFBImage.load(SPRITE_PATH)
        texture: OLEDTexture = OLEDTexture(image)

        frame_counter: int = 0
        current_frame: int = 0

        last_tick: int = time.ticks_ms()
        is_running: bool = True
        while is_running:
            try:
                # calculate delta time
                current_tick = time.ticks_ms()
                dt: int = time.ticks_diff(current_tick, last_tick)
                last_tick = current_tick
                
                # update
                frame_counter += dt
                if frame_counter >= ANIM_FRAME_DURATION_MS:
                    frame_counter = 0
                    current_frame += 1
                    current_frame %= ANIM_NUM_FRAMES

                # render
                oled.clear_background()
                oled.draw_texture(
                    texture,
                    x=0,
                    y=0,
                    sub_rect=Rect(
                        current_frame * SPRITE_WIDTH, 
                        0,
                        SPRITE_WIDTH,
                        SPRITE_HEIGHT
                    )
                )
                oled.display()

            except KeyboardInterrupt:
                logger.info("User requested application close")
                is_running = False


if __name__ == "__main__":
    sys.exit(main())
