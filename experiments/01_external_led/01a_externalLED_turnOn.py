# Run this file from MicroPico, watch the console (REPL) output.
# Wiring: GP15 -> resistor -> LED anode (+) -> LED cathode (-) -> GND
from machine import Pin
import time

print("01a: starting")
print("01a: setting up GP15 as output...")

# "LED" works across Pico, Pico 2, Pico W, and Pico 2 W
led = Pin(15, Pin.OUT)

print("01a: GP15 is ready, current value:", led.value())

if led.value():
    print("01a: Already active")
    print("Exiting")
else: 
    print("01a: turning LED ON...")
    led.on()
    print("01a: LED value now:", led.value(), "(1 = on)")
    print("01a: done, LED stays on")
