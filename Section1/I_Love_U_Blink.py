from machine import Pin
import time

led_external = Pin(1, Pin.OUT)
onboard_led = Pin("LED", Pin.OUT)
button = Pin(5, Pin.IN, Pin.PULL_UP)  # Wire: GP15 -> Button -> GND

MORSE_CODE = {
    "I": "..",
    "L": ".-..",
    "O": "---",
    "V": "...-",
    "E": ".",
    "U": "..-",
}

MESSAGE = "I LOVE U"
DOT_MS = 200

last_button_state = 1
last_press_time = 0
debounce_ms = 200

# Morse playback state
playing = False
schedule = []       # List of (led_on, duration_ms) tuples
step_index = 0
step_start_ms = 0


def set_leds(state):
    val = 1 if state else 0
    led_external.value(val)
    onboard_led.value(val)


def build_morse_schedule(text):
    steps = []
    words = text.upper().split(" ")

    for w_idx, word in enumerate(words):
        for c_idx, char in enumerate(word):
            code = MORSE_CODE.get(char)
            if not code:
                continue

            for s_idx, symbol in enumerate(code):
                on_time = DOT_MS if symbol == "." else DOT_MS * 3
                steps.append((True, on_time))

                # 1-unit gap between symbols in the same letter
                if s_idx < len(code) - 1:
                    steps.append((False, DOT_MS))

            # 3-unit gap between letters in the same word
            if c_idx < len(word) - 1:
                steps.append((False, DOT_MS * 3))

        # 7-unit gap between words
        if w_idx < len(words) - 1:
            steps.append((False, DOT_MS * 7))

    steps.append((False, 0))  # Ensure LEDs end OFF
    return steps


def start_morse():
    global playing, schedule, step_index, step_start_ms
    schedule = build_morse_schedule(MESSAGE)
    step_index = 0
    playing = True
    led_on, _ = schedule[0]
    set_leds(led_on)
    step_start_ms = time.ticks_ms()


def check_button():
    global last_button_state, last_press_time
    current_state = button.value()  # 0 when pressed, 1 when released
    now = time.ticks_ms()

    if last_button_state == 1 and current_state == 0:
        if time.ticks_diff(now, last_press_time) > debounce_ms:
            start_morse()
            last_press_time = now

    last_button_state = current_state


def update_morse():
    global playing, step_index, step_start_ms
    if not playing:
        return

    now = time.ticks_ms()
    _, duration = schedule[step_index]

    if time.ticks_diff(now, step_start_ms) >= duration:
        step_index += 1
        if step_index >= len(schedule):
            playing = False
            set_leds(False)
            return

        led_on, _ = schedule[step_index]
        set_leds(led_on)
        step_start_ms = now


# Start with both LEDs OFF
set_leds(False)

while True:
    check_button()
    update_morse()
    time.sleep_ms(10)