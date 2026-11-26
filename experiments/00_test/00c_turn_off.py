# 00c - turn the onboard LED off
# Run this file from MicroPico, watch the console (REPL) output.
from machine import Pin

print("00c: starting")
print("00c: setting up onboard LED as output...")

# "LED" works across Pico, Pico 2, Pico W, and Pico 2 W
led = Pin("LED", Pin.OUT) # Note: You can use simple integer 25 to reference on board LED

print("00c: LED is ready, current value:", led.value())
print("00c: turning LED OFF...")

led.off()

print("00c: LED value now:", led.value(), "(0 = off)")
print("00c: done, LED stays off")
