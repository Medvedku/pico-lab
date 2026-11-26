# pico-lab

Notes and experiments for Raspberry Pi Pico / Pico 2 (Logseq graph + MicroPython).

## First run after cloning

Binaries and diagrams are not in git. Fetch them from official sources:

```sh
python3 tools/download.py
```

This downloads everything into `assets/` (gitignored):

| Name | File |
|---|---|
| `nuke` | `assets/binaries/Nuke/flash_nuke.uf2` |
| `pico` | `assets/binaries/Pico/RPI_PICO-*.uf2` |
| `pico2` | `assets/binaries/Pico2/RPI_PICO2-*.uf2` |
| `pico-pinout` | `assets/schemes/pico-pinout.svg` |
| `pico2-pinout` | `assets/schemes/pico-2-r4-pinout.svg` |
| `picow-pinout` | `assets/schemes/picow-pinout.svg` |
| `pico2w-pinout` | `assets/schemes/pico2w-pinout.svg` |

Needs python3 only, no dependencies. Run one file with `python3 tools/download.py pico`, re-download with `--force`.

## Editor

Open in VSCodium. The MicroPico extension (`paulober.pico-w-go`, Open VSX) is listed in `.vscode/extensions.json`, Codium will prompt to install it. See `pages/Setup/MicroPico.md`.

## Layout

- `pages/` — Logseq pages (pinout, schemes, reset, MicroPico, testing, calculation)
- `experiments/` — MicroPython scripts, one folder per experiment:
  - `00_test/` — onboard LED on/blink/off
  - `01_external_led/` — external LED on GP15
  - `02_pwm_fade/` — PWM brightness fade
  - `03_analog_temp_ky013/` — NTC temperature on ADC0
- `utils/` — small PC-side electronics calculators (e.g. resistor calculation)
- `tools/download.py` — fetch firmware and schemes
- `tools/resize_rules.md` — spec for optimizing lab photos in `assets/photos/` (run only on request)
- `assets/` — downloaded files (not in git); user images in `assets/photos/` are tracked with Git LFS
