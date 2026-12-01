import time
from machine import Pin

led_external = Pin(12, Pin.OUT)  # Match the PICO 2W GP number that wire is plugged into
onboard_led = Pin("LED", Pin.OUT)

while True:
    led_external.toggle()
    onboard_led.toggle()
    time.sleep(1)
