tags:: #pico, #experiment, #microPython, #electronics

- ## Purpose
  - The purpose is to create the first simplest project for controlling connected components—in this case, a single external LED—and to demonstrate the basic methods of `machine.Pin`.
  - To run the code, connect the peripherals to the corresponding pins shown in the [Wiring](((a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c00))) section below.
  - Before connecting anything, read [[Lab/Testing LEDs]], [[Lab/Testing Resistors]], and [[Lab/Resistor Calculation]] to pick the right components.
  - The code lives in the `.py` files inside `experiments/01_external_led/` (e.g., [01b_externalLED_blinking.py](../experiments/01_external_led/01b_externalLED_blinking.py)).

- ## 01a Turn On
  id:: a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c01
  - File: `experiments/01_external_led/01a_externalLED_turnOn.py` — run this file.
  - Checks current state of `PIN` and changes its state to on using `.on()` method if needed.

- ## 01b Blink
  id:: a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c02
  - File: `experiments/01_external_led/01b_externalLED_blinking.py` — run this file.
  - Blinks external LED on GP15 forever, every `blink_interval` seconds ($1.0\ \text{s}$ by default). Stop with Ctrl+C in console.
  - Uses `.toggle()` to flip pin state each loop.
  - Ctrl+C prints `01b: stopped by user` and turns GP15 off.
  - ## Try it yourself
    - Change `blink_interval` to `0.2` for faster blink, `2.0` for slower.

- ## 01c Turn Off
  id:: a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c03
  - File: `experiments/01_external_led/01c_externalLED_turnOff.py` — run this file.
  - Checks current state of GP15 and turns LED off with `.off()` if it is on. If already off, prints message and exits.

- ## 01d SOS
  id:: a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c04
  - File: `experiments/01_external_led/01d_externalLED_sos.py` — run this file.
  - Blinks SOS in Morse code: `... --- ...`. Pattern list uses `1` = on, `0` = off, each bit lasts $0.15\ \text{s}$.
  - Runs sequence twice: first with `led.value(bit)`, then with shorthand `led(bit)`.

- ## 01e Mirroring Internal LED
  id:: a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c05
  - File: `experiments/01_external_led/01e_externalLED_mirroringInternalLED.py` — run this file.
  - Sets up onboard LED (`Pin("LED")`) and external LED on GP15.
  - Toggles external LED and sets onboard LED to opposite state (`not ext_led.value()`), so they alternate.
  - Pauses $0.2\ \text{s}$ per step for $5\ \text{s}$ total, then turns both LEDs off.

- ## 01f Strobe
  id:: a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c06
  - File: `experiments/01_external_led/01f_externalLED_Strobe.py` — run this file.
  - Defines `flash_code(count)` helper that flashes LED `count` times using `.high()` / `.low()`, each flash $0.1\ \text{s}$ on / $0.1\ \text{s}$ off.
  - Loops forever: 3 flashes, then $1.0\ \text{s}$ pause. Stop with Ctrl+C in console.
  - Ctrl+C prints `01f: stopped by user` and turns GP15 off.
  - ## Try it yourself
    - Change `flash_code(3)` to `flash_code(5)` for 5-flash strobe.
    - Change pause `time.sleep(1.0)` to change strobe rhythm.

- ## 01h PWM Dimming
  id:: a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c08
  - File: `experiments/01_external_led/01h_externalLED_pwmDimming.py` — run this file.
  - Wraps GP15 in `machine.PWM` at $1000\ \text{Hz}$ and smoothly fades LED brightness up and down in a continuous breathing loop using `.duty_u16(0..65535)`.
  - Cleans up hardware PWM via `.deinit()` and turns GP15 off when stopped with Ctrl+C.
  - ## Try it yourself
    - Drop `pwm.freq(1000)` to `pwm.freq(15)` to see individual PWM pulses flicker instead of smooth dimming.
    - Square the normalized duty ratio (`int((duty / 65535) ** 2 * 65535)`) for gamma-corrected brightness, making low-end fading look linear to the human eye.

- ## 01g Live Reconfig
  id:: a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c07
  - File: `experiments/01_external_led/01g_externalLED_liveReconfig.py` — run this file.
  - Shows switching pin mode at runtime with `led.init(...)`. Each step lasts $1.5\ \text{s}$.
  - Steps: `led.on()` normal push-pull output, then `led.init(Pin.IN)` high-impedance input (LED turns off, pin floats), then `led.init(Pin.OUT, value=1)` back to output on, then `led.off()`.

- ## Used `machine.Pin` & `machine.PWM` Methods
  - | Class | Method | Behavior | Used in |
    | :--- | :--- | :--- | :--- |
    | `Pin` | **`.on()`** | Sets output to logic high ($3.3\ \text{V}$, `1`) | [01a](((a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c01))), [01g](((a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c07))) |
    | `Pin` | **`.off()`** | Sets output to logic low ($0\ \text{V}$, `0`) | [01c](((a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c03))), [01e](((a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c05))), [01g](((a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c07))), [01h](((a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c08))) |
    | `Pin` | **`.toggle()`** | Inverts current output state (`1` $\rightarrow$ `0` or `0` $\rightarrow$ `1`) | [01b](((a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c02))), [01e](((a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c05))) |
    | `Pin` | **`.value()` / `.value(x)`** | Reads logic level (`0`/`1`) with no args, or sets state with `0`/`1` | [01a](((a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c01))), [01c](((a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c03))), [01d](((a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c04))), [01e](((a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c05))) |
    | `Pin` | **`led(x)` (`__call__`)** | Callable shorthand on `Pin`; identical to `.value(x)` | [01d](((a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c04))) |
    | `Pin` | **`.high()` / `.low()`** | Voltage-level aliases for `.on()` ($3.3\ \text{V}$) and `.off()` ($0\ \text{V}$) | [01f](((a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c06))) |
    | `Pin` | **`.init(...)`** | Reconfigures pin mode, pulls, or initial value at runtime (`Pin.OUT`, `Pin.IN`) | [01g](((a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c07))) |
    | `PWM` | **`.freq(hz)`** | Sets PWM switching frequency in Hz (or reads current frequency with no args) | [01h](((a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c08))) |
    | `PWM` | **`.duty_u16(x)`** | Sets active-high duty cycle from `0` (0%) to `65535` (100%) | [01h](((a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c08))) |
    | `PWM` | **`.deinit()`** | Disables PWM output on the pin and releases the hardware PWM slice | [01h](((a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c08))) |

- ## Wiring
  id:: a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c00
  - ![Experiment 01 - External LED](../assets/schemes/experiments/01/01_external_LED_schm.svg)