import os


def rmtree(path: str) -> None:
    """Recursively delete a directory and its contents (MicroPython-safe)."""
    try:
        for entry in os.ilistdir(path):
            name = entry[0]
            entry_type = entry[1]
            full_path = path + "/" + name
            if entry_type == 0x4000:  # directory
                rmtree(full_path)
            else:
                os.remove(full_path)
        os.rmdir(path)
    except OSError as e:
        print("Error deleting", path, ":", e)
