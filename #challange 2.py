#challange 2
from machine import Pin

leds = [Pin(18, Pin.OUT), Pin(19, Pin.OUT), Pin(20, Pin.OUT), Pin(21, Pin.OUT), Pin(22, Pin.OUT)]
buttons = [Pin(10, Pin.IN, Pin.PULL_DOWN), Pin(11, Pin.IN, Pin.PULL_DOWN),
           Pin(12, Pin.IN, Pin.PULL_DOWN), Pin(13, Pin.IN, Pin.PULL_DOWN),
           Pin(22, Pin.IN, Pin.PULL_DOWN)]

while True:
    for i in range(5):
        if buttons[i].value() == 1:
            leds[i].on()
        else:
            leds[i].off()
