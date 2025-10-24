from collections import namedtuple

from framebuf import FrameBuffer, MONO_VLSB
from micropython import const

from ofb_image import OFBImage
from ssd1306 import SSD1306


Rect = namedtuple(
    "Rect", [
        "x",
        "y",
        "width",
        "height"
    ]
)

class OLEDTexture(FrameBuffer):
    width: int
    height: int
    _buffer: bytearray

    def __init__(self, image: OFBImage) -> None:
        self.width = image.width
        self.height = image.height

        # Allocate framebuffer bytes correctly
        self._buffer = bytearray(image.width * ((image.height + 7) // 8))
        super().__init__(self._buffer, image.width, image.height, MONO_VLSB)

        for yy in range(image.height):
            for xx in range(image.width):
                col = image.get(xx, yy)
                self.pixel(xx, yy, col)

class OLED:
    width: int = const(128)
    height: int = const(64)

    _ssd1306: SSD1306
    _buffer: bytearray
    _frame_buffer: FrameBuffer

    def __init__(self, id: int = 0, scl: int = 22, sda: int = 21) -> None:
        self._ssd1306 = SSD1306()
        self._ssd1306.initialize()
        self._buffer = bytearray(self.width * (self.height // 8))
        self._frame_buffer = FrameBuffer(self._buffer, self.width, self.height, MONO_VLSB)

    def __enter__(self) -> 'OLED':
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> None:
        self._ssd1306.__exit__(exc_type, exc_value, traceback)

    def clear_background(self, value: int = 0x00) -> None:
        self._frame_buffer.fill(value)

    def draw_text(self, text: str, x: int, y: int, color: int = 0xff) -> None:
        self._frame_buffer.text(text, x, y, color)
    
    def draw_texture(self, texture: OLEDTexture, x: int, y: int, sub_rect: Rect) -> None:
        # draw only sub rect section of given texture
        for yy in range(sub_rect.height):
            for xx in range(sub_rect.width):
                # 
                sx = sub_rect.x + xx
                sy = sub_rect.y + yy

                # Make sure we don’t go out of bounds
                if 0 <= sx < texture.width and 0 <= sy < texture.height:
                    pixel_value = texture.pixel(sx, sy)
                    # Target coordinates on OLED
                    tx = x + xx
                    ty = y + yy
                    if 0 <= tx < self.width and 0 <= ty < self.height:
                        self._frame_buffer.pixel(tx, ty, pixel_value)

    def draw_circle(self, radius: int, x: int, y: int, color: int = 0xff, filled: bool = False) -> None:
        self._frame_buffer.ellipse(x, y, radius, radius, color, filled)

    def display(self) -> None:
        self._ssd1306.send_data(self._buffer)

