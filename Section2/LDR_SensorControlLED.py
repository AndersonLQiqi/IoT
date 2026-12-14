from machine import ADC, Pin, PWM
from time import sleep

# ADC to Potentiometer(Alternative Resistor)to LDR Sensor 
ldr = ADC(Pin(27))

# LED 
led = PWM(Pin(18))
led.freq(1000)


BRIGHT_READING = 60000

while True:

    # Read LDR in loop
    light_value = ldr.read_u16()

    # Calculate brightness based on actual LDR range
    brightness = ((BRIGHT_READING - light_value) * 65535 // BRIGHT_READING)
    # SUBTRACT is to Reverse the LDR brightness relationship dark => LED, bright => NO LED.
    # MULTIPLY is to Ensure brightness consistently across the reference range.
    # DIVIDE is the Determintor under what LDR condition the LED work work as 0 to 1 with the range
    
    # Restrict PWM to valid range
    brightness = max(0, min(65535, brightness))

    # Control LED using PWM
    led.duty_u16(brightness)

    # Calculate brightness percentage
    percentage = brightness * 100 // 65535

    # Display results
    print("--------------------------")
    print("LDR Reading:", light_value)
    print("PWM Value:", brightness)
    print("LED Brightness:", percentage, "%")

    sleep(0.1)
