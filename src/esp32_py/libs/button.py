from machine import Pin


class Button:
    _pin: Pin
    _last_pressed: bool

    def __init__(self, pin: int) -> None:
        self._pin = Pin(pin, Pin.IN)
        self._last_pressed = False

    def is_pressed(self) -> bool:
        return bool(self._pin.value())

    def just_pressed(self) -> bool:
        current = self.is_pressed()
        just = current and not self._last_pressed
        self._last_pressed = current
        return just
