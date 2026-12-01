from time import sleep
from machine import Pin

onboard_led = Pin("LED", Pin.OUT)

while True:
    onboard_led.toggle()
    sleep(0.5)