from machine import Pin
import time

print("01e: starting")

print("01e: setting up onboard LED as output...")
onboard = Pin("LED", Pin.OUT)
print("01e: current value of onboard LED:", onboard.value())

print("01e: setting up external LED on pin 15 as output...")
ext_led = Pin(15, Pin.OUT)
print("01e: current value of external LED:", ext_led.value())


pause = 0.2
duration = 5
count = 0


print(f"01e: Mirroring sequence {int(duration/pause)}x times in {duration} seconds time.")

while count <= int(duration/pause):
    ext_led.toggle()
    # Read ext_led state and set onboard LED to the opposite
    onboard.value(not ext_led.value())
    time.sleep(pause)
    count += 1
else:
    # Runs once the loop finishes normally
    ext_led.off()
    onboard.off()
    print(f"01e: Ending with status Onboard: {onboard.value()} and External {ext_led.value()}")
