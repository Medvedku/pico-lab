# 00b - blink the onboard LED forever
# Run this file from MicroPico, watch the console (REPL) output.
# Stop it with Ctrl+C in the console.
from machine import Pin
import time

print("00b: starting")
print("00b: setting up onboard LED as output...")

# "LED" works across Pico, Pico 2, Pico W, and Pico 2 W
led = Pin("LED", Pin.OUT) # Note: You can use simple integer 25 to reference on board LED

print("00b: LED is ready, current value:", led.value())

# Change this one number to blink faster or slower (seconds)
blink_interval = 1.0
print(f"00b: blinking every {blink_interval} second(s), press Ctrl+C to stop...")

count = 0
while True:
    count += 1
    led.toggle()
    print("00b: blink", count, "- LED value:", led.value())
    time.sleep(blink_interval)
