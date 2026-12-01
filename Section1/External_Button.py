from machine import Pin
import time

led_external = Pin(1, Pin.OUT)
onboard_led = Pin("LED", Pin.OUT)
button = Pin(5, Pin.IN, Pin.PULL_UP)  # Wire: GP15 -> Button -> GND

led_state = False
last_button_state = 1
last_press_time = 0
debounce_ms = 200


def check_button():
    global led_state, last_button_state, last_press_time
    current_state = button.value()  # 0 when pressed, 1 when released
    now = time.ticks_ms()

    # Trigger once when button transitions from unpressed (1) to pressed (0)
    if last_button_state == 1 and current_state == 0:
        if time.ticks_diff(now, last_press_time) > debounce_ms:
            led_state = not led_state
            led_external.value(1 if led_state else 0)
            onboard_led.value(1 if led_state else 0)
            last_press_time = now

    last_button_state = current_state


# Start with both LEDs OFF
led_external.value(0)
onboard_led.value(0)

while True:
    check_button()
    time.sleep_ms(10)