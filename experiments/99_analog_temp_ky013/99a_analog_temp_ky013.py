from machine import ADC, Pin
import math
import time

adc = ADC(Pin(26))  # GP26 = ADC0

R_SERIES = 10000.0  # 10 kOhm pevný rezistor (k GND)
R0 = 10000.0        # nominálny odpor NTC pri 25 °C
T0 = 298.15         # 25 °C v Kelvinoch
BETA = 3950.0       # B-konštanta NTC termistora

while True:
    raw = sum(adc.read_u16() for _ in range(16)) / 16.0

    if 0 < raw < 65535:
        # NTC je na hornej vetve deliča (3.3V -> NTC -> GP26 -> R_SERIES -> GND)
        r_ntc = R_SERIES * (raw / (65535.0 - raw))
        temp_k = 1.0 / ((1.0 / T0) + (1.0 / BETA) * math.log(r_ntc / R0))
        temp_c = temp_k - 273.15
        voltage = (raw / 65535.0) * 3.3
        print(f"raw={raw:.0f} | U={voltage:.3f} V | R={r_ntc:.0f} Ohm | T={temp_c:.2f} °C")
    else:
        print("Mimo rozsah (skontroluj zapojenie VCC / GND)")

    time.sleep(1)