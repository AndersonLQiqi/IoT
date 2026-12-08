from machine import Pin, PWM
import time

# Configure PWM output on LED at 1000 Hz
led = PWM(Pin(1))
led.freq(1000)

# Configure push buttons with internal pull-up resistors
btn_up = Pin(5, Pin.IN, Pin.PULL_UP)    # (+) Increase brightness
btn_down = Pin(13, Pin.IN, Pin.PULL_UP)  # (-) Decrease brightness

# 5 discrete brightness levels (0%, 25%, 50%, 75%, 100%)
# 16-bit duty cycle ranges from 0 to 65535
BRIGHTNESS_LEVELS = [0, 16384, 32768, 49151, 65535]
PERCENT_LABELS = ["0%", "25%", "50%", "75%", "100%"]

current_level = 0
led.duty_u16(BRIGHTNESS_LEVELS[current_level])
print(f"Level {current_level + 1}/5 | Brightness: {PERCENT_LABELS[current_level]}")

# Track previous button states (1 = unpressed, 0 = pressed)
prev_up = 1
prev_down = 1

while True:
    curr_up = btn_up.value()
    curr_down = btn_down.value()

    # Step up one level when (+) button is pressed
    if prev_up == 1 and curr_up == 0:
        if current_level < len(BRIGHTNESS_LEVELS) - 1:
            current_level += 1
            led.duty_u16(BRIGHTNESS_LEVELS[current_level])
            print(f"Level {current_level + 1}/5 | Brightness: {PERCENT_LABELS[current_level]}")
        time.sleep_ms(20)  # Debounce delay

    # Step down one level when (-) button is pressed
    if prev_down == 1 and curr_down == 0:
        if current_level > 0:
            current_level -= 1
            led.duty_u16(BRIGHTNESS_LEVELS[current_level])
            print(f"Level {current_level + 1}/5 | Brightness: {PERCENT_LABELS[current_level]}")
        time.sleep_ms(20)  # Debounce delay

    prev_up = curr_up
    prev_down = curr_down
    time.sleep_ms(10)
