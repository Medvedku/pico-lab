"""
Experiment 02c: Logic Gate - NOT
Input:
  - A: GP13 (Physical Pin 17) -> S1 to GND (Active-Low with PULL_UP)
Output:
  - Y: GP15 (Physical Pin 20) -> 150 Ohm -> Blue LED -> GND
"""

from machine import Pin
import time

# Configure input with internal pull-up resistor (1 = unpressed, 0 = pressed)
btn_a = Pin(13, Pin.IN, Pin.PULL_UP)

# Configure output LED (start in OFF state)
led_y = Pin(15, Pin.OUT, value=0)

last_state = None

print("NOT gate running. Press Ctrl+C to stop.")

try:
    while True:
        # Normalize active-low input to positive logic (True/1 = pressed, False/0 = unpressed)
        a = not btn_a.value()

        # NOT logic operation
        y = not a
        led_y.value(y)

        # Print truth-table state to REPL only when input changes
        current_state = (int(a), int(y))
        if current_state != last_state:
            print(f"A={current_state[0]} -> Y={current_state[1]}")
            last_state = current_state

        time.sleep_ms(10)

except KeyboardInterrupt:
    led_y.off()
    print("\nStopped. LED turned off.")
