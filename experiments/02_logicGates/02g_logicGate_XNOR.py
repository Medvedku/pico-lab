"""
Experiment 02g: Logic Gate - XNOR
Inputs:
  - A: GP13 (Physical Pin 17) -> S1 to GND (Active-Low with PULL_UP)
  - B: GP14 (Physical Pin 19) -> S2 to GND (Active-Low with PULL_UP)
Output:
  - Y: GP15 (Physical Pin 20) -> 150 Ohm -> Blue LED -> GND
"""

from machine import Pin
import time

# Configure inputs with internal pull-up resistors (1 = unpressed, 0 = pressed)
btn_a = Pin(13, Pin.IN, Pin.PULL_UP)
btn_b = Pin(14, Pin.IN, Pin.PULL_UP)

# Configure output LED (start in OFF state)
led_y = Pin(15, Pin.OUT, value=0)

last_state = None

print("XNOR gate running. Press Ctrl+C to stop.")

try:
    while True:
        # Normalize active-low inputs to positive logic (True/1 = pressed, False/0 = unpressed)
        a = not btn_a.value()
        b = not btn_b.value()

        # XNOR logic operation (True only when inputs match)
        y = a == b
        led_y.value(y)

        # Print truth-table state to REPL only when inputs change
        current_state = (int(a), int(b), int(y))
        if current_state != last_state:
            print(f"A={current_state[0]} | B={current_state[1]} -> Y={current_state[2]}")
            last_state = current_state

        time.sleep_ms(10)

except KeyboardInterrupt:
    led_y.off()
    print("\nStopped. LED turned off.")
