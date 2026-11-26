# Resize Rules — Lab Photos (`assets/photos/`)

Agent-readable specification for optimizing lab photos. Deterministic. Run only on request.

## Scope

- Target directory: `assets/photos/` only.
- File types: `.jpg`, `.jpeg`, `.png`, `.webp` only.
- Never touch `assets/schemes/` or `assets/binaries/`.
- Do not resize unless the user asks to run these rules.

## Dimensions

- Max longest edge: `1200` px, preserving aspect ratio.
- Use `Image.thumbnail((1200, 1200))`.
- Skip images already `<= 1200` px on both axes (report as skipped).

## Orientation & Metadata

- Apply `ImageOps.exif_transpose()` before resizing, so phone photos keep proper orientation.
- Strip EXIF metadata on save (do not pass `exif=`).

## Format & Quality

- Keep original format for `.jpg` / `.jpeg` / `.webp`.
- Convert `.png` photos larger than 500 KiB to `.jpg`.
- Save JPEGs with `quality=82, optimize=True`.

## Execution Method

- Zero permanent dependencies: run ephemerally via `uvx`:

```sh
uvx --from pillow python -c "..."
```

## Git LFS Handling

- Stage modified files: `git add assets/photos/`
- Verify with `git lfs status` that every modified photo remains tracked as an LFS object (`LFS: ...`, not a standard Git blob).

## Reporting

Print one line per file processed:

```
filename: WxH -> WxH (before KiB -> after KiB)
```

Example: `Lab_testLED_red.jpg: 4000x3000 -> 1200x900 (614 KiB -> 310 KiB)`
