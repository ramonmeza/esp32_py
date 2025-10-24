from time import localtime

import os


PRINT_LOGGER: bool = False

LoggingLevel = int
DEBUG: LoggingLevel = 0
INFO: LoggingLevel = 1
WARNING: LoggingLevel = 2
ERROR: LoggingLevel = 3
LoggingLevelStrings: list[str] = [
    "DEBUG",
    "INFO",
    "WARNING",
    "ERROR"
]

def get_timestamp_str(for_filename: bool = False) -> str:
    """
    Default format:  `YYYY-MM-dd hh:mm:ss`

    Filename format: `YYYYMMdd_hhmmss`
    """
    t = localtime()
    if for_filename:
        return f"{t[0]:04d}{t[1]:02d}{t[2]:02d}_{t[3]:02d}{t[4]:02d}{t[5]:02d}"
    else:
        return f"{t[0]:04d}-{t[1]:02d}-{t[2]:02d} {t[3]:02d}:{t[4]:02d}:{t[5]:02d}"


class Logger:
    def __init__(self) -> None:
        if "logs" not in os.listdir():
            os.mkdir("logs")
        self._log_path = rf"logs/log_{get_timestamp_str(for_filename=True)}.txt"
        self._fp = open(self._log_path, "a")
        self._current_logging_level = INFO
        self._print_to_console = False

    def set_level(self, level: LoggingLevel) -> None:
        self._current_logging_level = level

    def log(self, level: LoggingLevel, message: str) -> None:
        timestamp = get_timestamp_str()
        log_message = f"{timestamp}\t{LoggingLevelStrings[level]}\t{message}\n"

        if level >= self._current_logging_level:
            self._fp.write(log_message)
            self._fp.flush()
            
            if self._print_to_console:
                print(log_message, end="")

    def debug(self, message: str) -> None:
        self.log(DEBUG, message)

    def info(self, message: str) -> None:
        self.log(INFO, message)

    def warning(self, message: str) -> None:
        self.log(WARNING, message)

    def error(self, message: str) -> None:
        self.log(ERROR, message)


logger: Logger = Logger()
