from machine import I2C, Pin
from micropython import const

from mplogging import logger


class SSD1306:
    _init_sequence: list[bytes] = [
        b"\xae", # set display OFF
        b"\x20\x00", # horizontal addressing mode
        b"\x40", # set display start line
        b"\xa1", # column address 127 mapped to SEG0
        b"\xa8\x3f", # set multiplex ratio
        b"\xc8", # set COM output scan direction to reversed
        b"\xd3\x00", # set display offset
        b"\xda\x12", # set COM pins hardware config
        b"\xd5\x80", # set display clock div ratio/osc freq
        b"\xd9\xf1", # set precharge period
        b"\xdb\x30", # set VCOM deselect level
        b"\x81\xff", # set contrast (max)
        b"\xa4", # reset "entire display on"
        b"\xa6", # reset "inverted display"
        b"\x8d\x14", # set charge pump setting
        b"\xaf", # set display ON
    ]
    _i2c_addr: int = const(0x3c)

    _is_initialized: bool
    _i2c: I2C

    def __init__(self, id: int = 0, scl: int = 22, sda: int = 21) -> None:
        self._is_initialized = False
        self._i2c = I2C(id, scl=Pin(scl), sda=Pin(sda))

    def __enter__(self) -> 'SSD1306':
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> None:
        self.send_command(b"\xae") # set display OFF

    def initialize(self) -> bool:
        if self._is_initialized:
            logger.debug(f"{__class__}: Already initialized!")
            return True
        else:
            try:
                logger.info(f"SSD1306: Initializing...")
                for cmd in SSD1306._init_sequence:
                    self.send_command(cmd)
                logger.info(f"SSD1306: Successfully initialized!")
                return True
            except Exception as e:
                logger.error(str(e))
                return False

    def send_data(self, data: bytes) -> None:
        logger.debug(f"SSD1306: Sending data (hex) - {data.hex()}")
        self._i2c.writeto(self._i2c_addr, b"\x40" + data)

    def send_command(self, cmd_data: bytes) -> None:
        logger.debug(f"SSD1306: Sending command (hex) - {cmd_data.hex()}")
        self._i2c.writeto(self._i2c_addr, b"\x00" + cmd_data)
