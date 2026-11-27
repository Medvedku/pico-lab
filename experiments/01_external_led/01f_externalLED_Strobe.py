from machine import Pin
import time

led = Pin(15, Pin.OUT)

def flash_code(count: int) -> None:
    for _ in range(count):
        led.high()
        time.sleep(0.1)
        led.low()
        time.sleep(0.1)

try:
    while True:
        flash_code(3)
        time.sleep(1.0)
except KeyboardInterrupt:
    print("01f: stopped by user")
finally:
    led.off()
    print("01f: GP15 turned off")