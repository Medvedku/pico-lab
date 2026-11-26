from machine import Pin
import time

print("01d: starting")

led = Pin(15, Pin.OUT)

print("01d: GP15 is ready, current value:", led.value())

# Pattern: 1 = ON, 0 = OFF (SOS in Morse code)
sos = [
    1, 0, 1, 0, 1, 0,       # S (...)
    1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0,  # O (---)
    1, 0, 1, 0, 1, 0, 0, 0  # S (...) + pause
]

print("01d: Starting blinking sequence of SOS:")

for bit in sos:
    led.value(bit)
    time.sleep(0.15)


print("01d: Little break")

print("01d: Second run using shorthand for `.value()`")

for bit in sos:
    led(bit)
    time.sleep(0.15)

print("01d: Sequence done, current value:", led.value())