from machine import Pin, PWM
import time

pwm = PWM(Pin(15))
pwm.freq(1000)  # 1 kHz nosná frekvencia

while True:
    for duty in range(0, 65536, 1024):
        pwm.duty_u16(duty)
        time.sleep(0.01)
    for duty in range(65535, -1, -1024):
        pwm.duty_u16(duty)
        time.sleep(0.01)