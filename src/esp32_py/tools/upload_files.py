import subprocess


# upload main.py
result = subprocess.run([
        "mpremote",
        "fs",
        "cp",
        "./src/esp32_py/main.py",
        ":main.py"
    ],
    capture_output=True
)
assert result.returncode == 0

# mkdir apps/
subprocess.run([
        "mpremote",
        "fs",
        "mkdir",
        "apps"
    ]
)

# upload apps/
result = subprocess.run([
        "mpremote",
        "fs",
        "cp",
        "-r",
        "./src/esp32_py/apps/.",
        ":apps"
    ],
    capture_output=True
)
assert result.returncode == 0


# mkdir libs/
subprocess.run([
        "mpremote",
        "fs",
        "mkdir",
        "libs"
    ]
)

# upload libs/
result = subprocess.run([
        "mpremote",
        "fs",
        "cp",
        "-r",
        "./src/esp32_py/libs/.",
        ":libs"
    ],
    capture_output=True
)
assert result.returncode == 0


# mkdir assets/
subprocess.run([
        "mpremote",
        "fs",
        "mkdir",
        "assets"
    ]
)

# upload assets/
result = subprocess.run([
        "mpremote",
        "fs",
        "cp",
        "-r",
        "./src/esp32_py/assets/.",
        ":assets"
    ],
    capture_output=True
)
assert result.returncode == 0

# reset
subprocess.run([
        "mpremote",
        "reset"
    ]
)