from machine import Pin
import time

led = Pin(15, Pin.OUT)

# 1. Normal push-pull output (3.3V driven)
led.on()
print("Push-pull ON, value:", led.value())
time.sleep(1.5)

# 2. Switch to high-impedance input on the fly (LED turns off because pin disconnects)
led.init(Pin.IN)
print("Switched to Pin.IN (high-Z), floating read:", led.value())
time.sleep(1.5)

# 3. Re-initialize back to output with initial value=1
led.init(Pin.OUT, value=1)
print("Back to Pin.OUT with value=1")
time.sleep(1.5)
led.off()