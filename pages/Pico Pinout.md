tags:: #pico, #pinout, #hardware

- ## Prehľad
	- Raspberry Pi Pico (RP2040) a Pico 2 (RP2350) — rovnaký typ pinov, iný čip.
	- **Pozor: logika je 3.3V. Piny nie sú 5V tolerantné.** 5V na GPIO zničí dosku.
	- Univerzálne GPIO: `GP0` až `GP29`. Nie všetky sú na konektore vyvedené.
	- `GP29` je vnútorný merací pin (ADC3, `VSYS/3`). Na doske Pico nie je ako bežné GPIO vonku.
	- `RUN` = reset, `BOOTSEL` = tlačidlo na BOOTSEL mód. Postup resetu: [[Reset Pico to Stock]].
- ## Napájanie a zem
	- `VBUS` — 5V vstup z USB. Napájanie dosky.
	- `VSYS` — bypass napájania, 1.8V až 5.5V vstup.
	- `3V3(OUT)` — 3.3V výstup z regulátora na doske. Pre externé zariadenia, nie vstup.
	- `3V3_EN` — zapnutie/vypnutie 3.3V regulátora. Nízka úroveň vypne 3.3V vetvu.
	- `ADC_VREF` — referenčné napätie pre ADC. Normálne na 3.3V. Lepšia presnosť = stabilné napätie.
	- `GND` — zem. Spoločná zem pre všetky zariadenia.
	- `AGND` — analógová zem (na niektorých doskách Pico 2 / W). Pre ADC, blízko `ADC_VREF`.
	- Pravidlo: napájaj cez `VBUS` alebo `VSYS`, meraj cez `3V3(OUT)`, nikdy 5V na GPIO.
- ## Digitálne a programovateľné I/O
	- `GPIO` `GP0` až `GP28` — digitálne vstupy/výstupy, pull-up/pull-down, prerušenia.
	- `PWM` — 16 kanálov (8 slice x 2 výstupy). Každý `GP0` až `GP22` patrí k jednému slice. Použiť len keď to HW dovoľuje, overiť v datasheete.
	- `PIO` — 2 bloky (PIO0, PIO1), 8 stavových automatov (state machines). Každý `GP0` až `GP28` môže byť PIO pin, podľa blokovania.
	- `GP26`, `GP27`, `GP28` — aj ADC0, ADC1, ADC2. Digitalne ich možno použiť, ale potom nie ako ADC.
	- `GP29` — na doske nie je bežné GPIO. Pozri prehľad vyššie.
- ## Analógové vstupy
	- `ADC0` na `GP26` — externý analógový vstup 0 až 3.3V.
	- `ADC1` na `GP27` — externý analógový vstup 1.
	- `ADC2` na `GP28` — externý analógový vstup 2.
	- `ADC3` na `GP29` — interný. Meria `VSYS/3`. Nie je vonku na doske Pico.
	- `ADC4` — interný senzor teploty čipu. Nie je pin.
	- ADC rozsah: 0 až 3.3V, 12-bit. Nad 3.3V poškodíš pin.
	- DAC: **žiadny**. Žiadny analógový výstup na doske.
- ## Komunikačné zbernice
	- `UART0`, `UART1` — sériová linka TX/RX.
	- `I2C0`, `I2C1` — I2C zbernica SDA/SCL.
	- `SPI0`, `SPI1` — SPI zbernica RX/MISO, CSn, SCK, TX/MOSI.
	- Jeden pin = jedna alternatívna funkcia naraz. Pred zapojením vyber zbernicu, potom pin z tabuľky.
- ## Systémová kontrola a ladenie
	- `RUN` — reset pin. Nízka úroveň = reset. Vysoká = normálny beh. Nie je GPIO.
	- `BOOTSEL` — tlačidlo na doske. Pri zapnutí drží BOOTSEL mód. Viac v [[Reset Pico to Stock]].
	- `SWCLK` — SWD hodiny pre ladenie externým debagerom.
	- `SWDIO` — SWD dáta pre ladenie.
	- `GND` pri SWD — zem pre debager.
	- SWD piny nie sú voľné GPIO počas ladenia.
- ## Mapovanie I2C0 / I2C1
	- Vyber zbernicu. Vyber pin z riadka. SDA a SCL musia mať pull-up odpory na 3.3V.
	- | Zbernica | SDA | SCL |
	- |---|---|---|
	- | I2C0 | GP0, GP4, GP8, GP12, GP16, GP20, GP24, GP28 | GP1, GP5, GP9, GP13, GP17, GP21, GP25, GP29 |
	- | I2C1 | GP2, GP6, GP10, GP14, GP18, GP22, GP26 | GP3, GP7, GP11, GP15, GP19, GP23, GP27 |
	- Pozor: `GP29` ako SCL na doske Pico nie je dostupné ako vonkajší pin. Použi iný pin.
- ## Mapovanie SPI0 / SPI1
	- `RX` = MISO (vstup), `TX` = MOSI (výstup), `SCK` = hodiny, `CSn` = výber čipu, aktívny v 0.
	- | Zbernica | RX / MISO | CSn | SCK | TX / MOSI |
	- |---|---|---|---|---|
	- | SPI0 | GP0, GP4, GP16, GP20 | GP1, GP5, GP17 | GP2, GP6, GP18 | GP3, GP7, GP19 |
	- | SPI1 | GP8, GP12, GP24, GP28 | GP9, GP13, GP25 | GP10, GP14, GP26 | GP11, GP15, GP27 |
- ## Mapovanie UART0 / UART1
	- Prekríž TX na RX druhej strany. Spoločná zem. 3.3V logika.
	- | Zbernica | TX | RX |
	- |---|---|---|
	- | UART0 | GP0, GP12, GP16, GP28 | GP1, GP13, GP17, GP29 |
	- | UART1 | GP4, GP8, GP20, GP24 | GP5, GP9, GP21, GP25 |
	- Pozor: `GP29` ako RX na doske Pico nie je dostupné ako vonkajší pin. Použi iný pin.
- ## MicroPython ukážka
	- ```python
	  from machine import Pin, I2C, SPI, UART
	  # I2C0 na GP0 (SDA) + GP1 (SCL), 400 kHz
	  i2c0 = I2C(0, sda=Pin(0), scl=Pin(1), freq=400_000)
	  # I2C1 na GP2 (SDA) + GP3 (SCL), 400 kHz
	  i2c1 = I2C(1, sda=Pin(2), scl=Pin(3), freq=400_000)
	  # SPI0: RX=GP0, CSn=GP1, SCK=GP2, TX=GP3, 10 MHz
	  spi0 = SPI(0, baudrate=10_000_000, rx=Pin(0), cs=Pin(1), sck=Pin(2), tx=Pin(3))
	  # SPI1: RX=GP8, CSn=GP9, SCK=GP10, TX=GP11, 10 MHz
	  spi1 = SPI(1, baudrate=10_000_000, rx=Pin(8), cs=Pin(9), sck=Pin(10), tx=Pin(11))
	  # UART0: TX=GP0, RX=GP1, 115200 baud
	  uart0 = UART(0, tx=Pin(0), rx=Pin(1), baudrate=115200)
	  # UART1: TX=GP4, RX=GP5, 115200 baud
	  uart1 = UART(1, tx=Pin(4), rx=Pin(5), baudrate=115200)
	  ```
	- Pred spustením: pin musí byť z tabuľky pre zvolenú zbernicu. Inak MicroPython vyhodí chybu.
- ## Súvisí
	- [[Reset Pico to Stock]]
	- Ak doska nefunguje, najprv reset: [[Reset Pico to Stock]].
