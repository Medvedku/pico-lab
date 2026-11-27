# 01h - smoothly dim and brighten the external LED using PWM
# Run this file from MicroPico, watch the console (REPL) output.
# Stop it with Ctrl+C in the console.
from machine import Pin, PWM
import time

print("01h: starting")
print("01h: setting up GP15 as PWM output...")

pwm = PWM(Pin(15))
pwm.freq(1000)  # 1 kHz carrier frequency (flicker-free to the human eye)

# Step size out of 65535 (16-bit duty cycle resolution on RP2040/RP2350)
step = 1024
step_delay = 0.015

print(f"01h: PWM ready at {pwm.freq()} Hz, breathing forever (press Ctrl+C to stop)...")

cycle = 0
try:
    while True:
        cycle += 1
        print(f"01h: cycle {cycle} - fading up")
        for duty in range(0, 65536, step):
            pwm.duty_u16(duty)
            time.sleep(step_delay)

        print(f"01h: cycle {cycle} - fading down")
        for duty in range(65535, -1, -step):
            pwm.duty_u16(duty)
            time.sleep(step_delay)
except KeyboardInterrupt:
    print("01h: stopped by user")
finally:
    pwm.duty_u16(0)
    pwm.deinit()
    Pin(15, Pin.OUT).off()
    print("01h: PWM deinitialized, GP15 turned off")