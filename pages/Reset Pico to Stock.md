tags:: #pico, #troubleshooting, #firmware

- ## What you need
	- Pico / Pico 2 (RP2040 or RP2350)
	- Micro-USB cable and a PC
	- Wipe file: [`flash_nuke.uf2`](https://github.com/raspberrypi/pico-sdk-prebuilts/releases/latest/download/nuke_universal.uf2) — official Raspberry Pi file
	- Get it locally: `python3 tools/download.py nuke` → `assets/binaries/Nuke/flash_nuke.uf2` (binaries are not in git)
- ## Steps
	- 1. Unplug the Pico.
	- 2. Hold the `BOOTSEL` button and plug the Pico into the PC with the cable. Keep holding `BOOTSEL`.
	- 3. A USB drive appears: Pico 1 = `RPI-RP2`, Pico 2 = `RP2350`. Release `BOOTSEL`.
	- 4. Copy `flash_nuke.uf2` onto that drive.
	- 5. The Pico reboots in a few seconds and the drive disappears.
- ## Done
	- Flash is wiped. The Pico is blank, like from the factory.
	- Copy a new firmware `.uf2` the same way (hold `BOOTSEL`, plug in, drag file).
	- MicroPython firmware: `python3 tools/download.py pico pico2` → `assets/binaries/Pico/` and `assets/binaries/Pico2/`.
	- Note: wipe erases everything on the Pico, including your code.
