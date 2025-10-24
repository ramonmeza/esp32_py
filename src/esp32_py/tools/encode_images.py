from PIL import Image

from esp32_py.libs.ofb_image import OFBImage


def from_pillow(img: Image.Image) -> OFBImage:
    mono = img.convert("1")  # force 1-bit mode
    width, height = mono.size
    pixels = mono.load()

    # Initialize empty framebuffer (all zeros)
    data = bytearray((width * height + 7) // 8)
    ofb = OFBImage(width, height, data)

    # Set pixels according to Pillow data
    for y in range(height):
        for x in range(width):
            ofb.set(x, y, int(pixels[x, y]))
    return ofb


img = Image.open(r"D:\code\esp32\esp32_fun\data\cat01_idle_blink_strip8.png")
ofb = from_pillow(img)
OFBImage.save(ofb, r"D:\code\esp32\esp32_fun\src\esp32_py\assets\cat.ofb")
