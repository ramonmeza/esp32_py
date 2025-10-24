import struct


class OFBImage:
    """
    OLED Frame Buffer Format

    2 bytes: width (uint16, little endian)
    2 bytes: height (uint16, little endian)
    n bytes: pixel data (bit-packed, same as framebuf layout)
    """
    width: int
    height: int
    data: bytearray

    def __init__(self, width: int, height: int, data: bytearray) -> None:
        self.width = width
        self.height = height
        self.data = data

    def get(self, x: int, y: int) -> int:
        if not (0 <= x < self.width and 0 <= y < self.height):
            return 0  # out of bounds = off

        index = x + (y // 8) * self.width
        bit = 1 << (y % 8)
        return 1 if (self.data[index] & bit) else 0

    def set(self, x: int, y: int, value: int) -> None:
        if not (0 <= x < self.width and 0 <= y < self.height):
            return  # ignore out-of-bounds safely

        index = x + (y // 8) * self.width
        mask = 1 << (y % 8)

        if value & 1 or value > 0:
            self.data[index] |= mask
        else:
            self.data[index] &= ~mask

    @staticmethod
    def to_bytes(ofb: 'OFBImage') -> bytes:
        return struct.pack("<HH", ofb.width, ofb.height) + ofb.data

    @staticmethod
    def load(path: str) -> 'OFBImage':
        with open(path, "rb") as fp:
            header = fp.read(4)
            w, h = struct.unpack("<HH", header)
            data = bytearray(fp.read())
            return OFBImage(w, h, data)

    @staticmethod
    def save(ofb: 'OFBImage', path: str) -> None:
        with open(path, "wb") as fp:
            fp.write(OFBImage.to_bytes(ofb))
