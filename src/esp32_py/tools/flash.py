import subprocess


firmware_path = r"D:/code/esp32/esp32_fun/firmware/ESP32_GENERIC-20250911-v1.26.1.bin"
result = subprocess.run([
        "esptool",
        "-p",
        "COM3",
        "--baud",
        "460800",
        "write-flash",
        "0x1000",
        firmware_path
    ],
    capture_output=True
)
assert result.returncode == 0
