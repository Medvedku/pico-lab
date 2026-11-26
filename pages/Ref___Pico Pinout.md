tags:: #pico, #pinout, #hardware

- ## Overview
  - Raspberry Pi Pico (RP2040) and Pico 2 (RP2350) — same pinout layout, different chip.
  - **Warning:** logic is $3.3\ \text{V}$. Pins are not $5\ \text{V}$ tolerant. Applying $5\ \text{V}$ to a GPIO will destroy the board.
  - General-purpose GPIO: `GP0` through `GP29`. Not all are broken out to external headers.
  - `GP29` is an internal measurement pin (ADC3, `VSYS/3`). On the Pico board, it is not exposed as a standard external GPIO.
  - `RUN` = reset, `BOOTSEL` = button for BOOTSEL mode. Reset procedure: [[Setup/Reset Pico to Stock]].
- ## Power and Ground
  - `VBUS` — $5\ \text{V}$ input from USB. Powers the board.
  - `VSYS` — power input bypass, $1.8\ \text{V}$ to $5.5\ \text{V}$ input.
  - `3V3(OUT)` — $3.3\ \text{V}$ output from the onboard regulator. For external devices, not an input.
  - `3V3_EN` — enables/disables the $3.3\ \text{V}$ regulator. Pulling low shuts down the $3.3\ \text{V}$ rail.
  - `ADC_VREF` — reference voltage for the ADC. Normally tied to $3.3\ \text{V}$. Better accuracy = stable voltage.
  - `GND` — ground. Common ground for all devices.
  - `AGND` — analog ground (on some Pico 2 / W boards). For ADC, located near `ADC_VREF`.
  - Rule: power via `VBUS` or `VSYS`, supply peripherals via `3V3(OUT)`, never apply $5\ \text{V}$ to GPIO.
- ## Digital and Programmable I/O
  - `GPIO` `GP0` through `GP28` — digital inputs/outputs, pull-up/pull-down, interrupts.
  - `PWM` — 16 channels (8 slices x 2 outputs). Every pin from `GP0` to `GP22` belongs to a slice. Use only when hardware permits; verify in the datasheet.
  - `PIO` — 2 blocks (PIO0, PIO1), 8 state machines total. Any `GP0` through `GP28` can be a PIO pin, subject to block allocation.
  - `GP26`, `GP27`, `GP28` — also serve as ADC0, ADC1, ADC2. Can be used digitally, though not simultaneously as ADC.
  - `GP29` — not a standard external GPIO on the board. See overview above.
- ## Analog Inputs
  - `ADC0` on `GP26` — external analog input 0 to $3.3\ \text{V}$.
  - `ADC1` on `GP27` — external analog input 1.
  - `ADC2` on `GP28` — external analog input 2.
  - `ADC3` on `GP29` — internal. Measures `VSYS/3`. Not exposed externally on the Pico board.
  - `ADC4` — internal chip temperature sensor. Not a physical pin.
  - ADC range: 0 to $3.3\ \text{V}$, 12-bit. Exceeding $3.3\ \text{V}$ will damage the pin.
  - DAC: **none**. No onboard analog output.
- ## Communication Buses
  - `UART0`, `UART1` — serial line TX/RX.
  - `I2C0`, `I2C1` — I2C bus SDA/SCL.
  - `SPI0`, `SPI1` — SPI bus RX/MISO, CSn, SCK, TX/MOSI.
  - One pin = one alternate function at a time. Before wiring, select the bus, then pick valid pins from the list below.
- ## System Control and Debugging
  - `RUN` — reset pin. Low = reset. High = normal operation. Not a GPIO.
  - `BOOTSEL` — onboard button. Holding it on power-up enters BOOTSEL mode. More in [[Setup/Reset Pico to Stock]].
  - `SWCLK` — SWD clock for debugging with an external debugger.
  - `SWDIO` — SWD data for debugging.
  - `GND` next to SWD — ground for the debugger.
  - SWD pins are not available as free GPIOs during debugging.
- ## I2C0 / I2C1 Pin Mapping
  - Choose a bus. Pick pins from its row. SDA and SCL require pull-up resistors to $3.3\ \text{V}$.
  - `I2C0`: SDA GP0/GP4/GP8/GP12/GP16/GP20/GP24/GP28, SCL GP1/GP5/GP9/GP13/GP17/GP21/GP25/GP29
  - `I2C1`: SDA GP2/GP6/GP10/GP14/GP18/GP22/GP26, SCL GP3/GP7/GP11/GP15/GP19/GP23/GP27
  - Note: `GP29` as SCL is not exposed as an external pin on the Pico board. Use another pin.
- ## SPI0 / SPI1 Pin Mapping
  - `RX` = MISO (input), `TX` = MOSI (output), `SCK` = clock, `CSn` = chip select, active low.
  - `SPI0`: RX GP0/GP4/GP16/GP20, CSn GP1/GP5/GP17, SCK GP2/GP6/GP18, TX GP3/GP7/GP19
  - `SPI1`: RX GP8/GP12/GP24/GP28, CSn GP9/GP13/GP25, SCK GP10/GP14/GP26, TX GP11/GP15/GP27
- ## UART0 / UART1 Pin Mapping
  - Cross-connect TX to RX on the other device. Common ground. $3.3\ \text{V}$ logic.
  - `UART0`: TX GP0/GP12/GP16/GP28, RX GP1/GP13/GP17/GP29
  - `UART1`: TX GP4/GP8/GP20/GP24, RX GP5/GP9/GP21/GP25
  - Note: `GP29` as RX is not exposed as an external pin on the Pico board. Use another pin.
- ## MicroPython Example
  - ```python
	  from machine import Pin, I2C, SPI, UART
	  # I2C0 on GP0 (SDA) + GP1 (SCL), 400 kHz
	  i2c0 = I2C(0, sda=Pin(0), scl=Pin(1), freq=400_000)
	  # I2C1 on GP2 (SDA) + GP3 (SCL), 400 kHz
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
- Before running: the pin must match the table for the selected bus; otherwise, MicroPython will raise an error.
- ## Related
  - [[Setup/Reset Pico to Stock]]
  - If the board is unresponsive, reset first: [[Setup/Reset Pico to Stock]].