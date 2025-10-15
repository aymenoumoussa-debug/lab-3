#challange 3
from machine import Pin
import time

led = Pin(18, Pin.OUT)
button = Pin(22, Pin.IN, Pin.PULL_DOWN)

led_state = False
last_button = 0

while True:
    current = button.value()
    if current == 1 and last_button == 0:
        led_state = not led_state
        led.value(led_state)
        time.sleep(0.3)   # simple debounce
    last_button = current
