from time import sleep
from machine import Pin, PWM

led_pin = Pin(1, Pin.OUT)
pwm = PWM(led_pin, freq=1000)  # 1 kHz avoids visible flicker during dimming

while True:
    # Fade in (0 -> 65535)
    for duty in range(0, 65536, 1024):
        pwm.duty_u16(duty)
        sleep(0.01)

    # Fade out (65535 -> 0)
    for duty in range(65535, -1, -1024):
        pwm.duty_u16(duty)
        sleep(0.01)