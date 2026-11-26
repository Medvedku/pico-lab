# Run this file from MicroPico, watch the console (REPL) output.
# Wiring: GP15 -> resistor -> LED anode (+) -> LED cathode (-) -> GND
from machine import Pin
import time

print("01c: starting")
print("01c: setting up GP15 as output...")

# "LED" works across Pico, Pico 2, Pico W, and Pico 2 W
led = Pin(15, Pin.OUT)

print("01c: GP15 is ready, current value:", led.value())

if led.value():
    print("01c: turning LED OFF...")
    led.off()
    print("01c: LED value now:", led.value(), "(0) = off)")
    print("01c: done, LED turned off")
else: 
    print("01c: Already turned off")
    print("Exiting")