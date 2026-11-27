# 01b - blink the onboard LED forever
# Run this file from MicroPico, watch the console (REPL) output.
# Stop it with Ctrl+C in the console.
from machine import Pin
import time

print("01b: starting")
print("01b: setting up onboard LED as output...")

led = Pin(15, Pin.OUT) # Note: You can use simple integer 25 to reference on board LED

print("01b: GP15 is ready, current value:", led.value())

# Change this one number to blink faster or slower (seconds)
blink_interval = 1.0
print(f"01b: blinking every {blink_interval} second(s), press Ctrl+C to stop...")


count = 0
try:
    while True:
        count += 1
        led.toggle()
        print("00b: blink", count, "- LED value:", led.value())
        time.sleep(blink_interval)
except KeyboardInterrupt:
    print("01b: stopped by user")
finally:
    led.off()
    print("01b: GP15 turned off")
