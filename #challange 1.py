#challange 1
from machine import Pin

led = Pin(18, Pin.OUT)
button = Pin(22, Pin.IN, Pin.PULL_DOWN)

while True:
    if button.value() != 1:   # not pressed
        led.on()
    else:                     # pressed
        led.off()
