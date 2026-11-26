#!/usr/bin/env python3
"""Download Pico files from official sources.

Binaries and schemes are not stored in git (see .gitignore). Run this to fetch them.

Usage:
    python3 tools/download.py             # download all missing files
    python3 tools/download.py pico pico2  # download only selected
    python3 tools/download.py --force     # re-download even if present

Files:
    nuke   -> assets/binaries/Nuke/flash_nuke.uf2    (Raspberry Pi, GitHub)
    pico   -> assets/binaries/Pico/RPI_PICO-*.uf2    (MicroPython, micropython.org)
    pico2  -> assets/binaries/Pico2/RPI_PICO2-*.uf2  (MicroPython, micropython.org)
    pico-pinout   -> assets/schemes/pico-pinout.svg
    pico2-pinout  -> assets/schemes/pico-2-r4-pinout.svg
    picow-pinout  -> assets/schemes/picow-pinout.svg
    pico2w-pinout -> assets/schemes/pico2w-pinout.svg
    (schemes: Raspberry Pi documentation, raspberrypi.com)

Stdlib only. No dependencies.
"""

import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Pinned official URLs. Bump version here when you want a newer release.
FILES = {
    "nuke": (
        "https://github.com/raspberrypi/pico-sdk-prebuilts/"
        "releases/latest/download/nuke_universal.uf2",
        "assets/binaries/Nuke/flash_nuke.uf2",
        "uf2",
    ),
    "pico": (
        "https://micropython.org/resources/firmware/"
        "RPI_PICO-20260824-v1.29.0.uf2",
        "assets/binaries/Pico/RPI_PICO-20260824-v1.29.0.uf2",
        "uf2",
    ),
    "pico2": (
        "https://micropython.org/resources/firmware/"
        "RPI_PICO2-20260824-v1.29.0.uf2",
        "assets/binaries/Pico2/RPI_PICO2-20260824-v1.29.0.uf2",
        "uf2",
    ),
    "pico-pinout": (
        "https://www.raspberrypi.com/documentation/microcontrollers/"
        "images/pico-pinout.svg",
        "assets/schemes/pico-pinout.svg",
        "svg",
    ),
    "pico2-pinout": (
        "https://www.raspberrypi.com/documentation/microcontrollers/"
        "images/pico-2-r4-pinout.svg",
        "assets/schemes/pico-2-r4-pinout.svg",
        "svg",
    ),
    "picow-pinout": (
        "https://www.raspberrypi.com/documentation/microcontrollers/"
        "images/picow-pinout.svg",
        "assets/schemes/picow-pinout.svg",
        "svg",
    ),
    "pico2w-pinout": (
        "https://www.raspberrypi.com/documentation/microcontrollers/"
        "images/pico2w-pinout.svg",
        "assets/schemes/pico2w-pinout.svg",
        "svg",
    ),
}

UF2_MAGIC = b"UF2\n"  # first 4 bytes of every UF2 block (0x0A324655 LE)


def download(name: str, url: str, dest: Path, kind: str, force: bool) -> bool:
    dest = ROOT / dest
    if dest.exists() and not force:
        print(f"skip {name}: {dest} exists (use --force to re-download)")
        return True

    print(f"download {name}: {url}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(".tmp")

    req = urllib.request.Request(url, headers={"User-Agent": "pico-lab-downloader/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=60) as resp, tmp.open("wb") as f:
            while chunk := resp.read(8192):
                f.write(chunk)
    except Exception as e:
        tmp.unlink(missing_ok=True)
        print(f"error {name}: {e}", file=sys.stderr)
        return False

    data = tmp.read_bytes()
    head = data.lstrip()[:5]
    valid = data[:4] == UF2_MAGIC if kind == "uf2" else head in (b"<?xml", b"<svg")
    if len(data) < 1024 or not valid:
        tmp.unlink(missing_ok=True)
        print(f"error {name}: not a valid {kind} file, deleted", file=sys.stderr)
        return False

    if kind == "svg":
        data = fix_svg_size(data)
        tmp.write_bytes(data)

    tmp.replace(dest)
    print(f"ok {name}: {dest} ({len(data) / 1024:.0f} KiB)")
    return True


SVG_WIDTH = 842  # unify all scheme widths (others are natively 842)


def fix_svg_size(data: bytes) -> bytes:
    """Set SVG width to 842, height scaled by viewBox ratio.

    pico-2-r4-pinout.svg ships with only viewBox (no width/height).
    Logseq renders such SVGs at zero size. Setting an explicit size
    fixes that and unifies all schemes to the same width.
    """
    text = data.decode("utf-8", errors="ignore")
    m = re.search(r"<svg[^>]*>", text)
    if not m:
        return data
    vb = re.search(r'viewBox="([\d.\s-]+)"', m.group(0))
    if not vb:
        return data
    parts = vb.group(1).split()
    if len(parts) != 4:
        return data
    vw, vh = float(parts[2]), float(parts[3])
    if vw == 0:
        return data
    height = round(SVG_WIDTH * vh / vw, 2)
    tag = re.sub(r'\s*(width|height)="[^"]*"', "", m.group(0))
    tag = tag[:-1] + f' width="{SVG_WIDTH}" height="{height}">'
    return (text[: m.start()] + tag + text[m.end():]).encode()


def main(argv: list[str]) -> int:
    force = "--force" in argv
    args = [a for a in argv if not a.startswith("--")]

    if not args:
        names = list(FILES)
    else:
        names = args
        unknown = [n for n in names if n not in FILES]
        if unknown:
            print(f"unknown: {', '.join(unknown)}", file=sys.stderr)
            print(f"choose from: {', '.join(FILES)}", file=sys.stderr)
            return 2

    ok = all(download(n, *FILES[n], force=force) for n in names)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
