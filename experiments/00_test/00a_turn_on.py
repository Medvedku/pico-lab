# 00a - turn the onboard LED on
# Run this file from MicroPico, watch the console (REPL) output.
from machine import Pin

print("00a: starting")
print("00a: setting up onboard LED as output...")

# "LED" works across Pico, Pico 2, Pico W, and Pico 2 W
led = Pin("LED", Pin.OUT)  # Note: You can use simple integer 25 to reference on board LED

print("00a: LED is ready, current value:", led.value())

print("00a: turning LED ON...")

led.on()

print("00a: LED value now:", led.value(), "(1 = on)")
print("00a: done, LED stays on")
