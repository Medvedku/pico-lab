# 01a - blink an external LED on GP15
# Run this file from MicroPico, watch the console (REPL) output.
# Stop it with Ctrl+C in the console.
# Wiring: GP15 -> resistor -> LED anode (+) -> LED cathode (-) -> GND
from machine import Pin
import time

print("01a: starting")
print("01a: setting up GP15 as output...")
led = Pin(15, Pin.OUT)
print("01a: GP15 is ready, current value:", led.value())

# Change this one number to blink faster or slower (seconds)
blink_interval = 0.5
print(f"01a: blinking every {blink_interval} second(s), press Ctrl+C to stop...")

count = 0
while True:
    count += 1
    led.toggle()
    print("01a: blink", count, "- GP15 value:", led.value())
    time.sleep(blink_interval)
