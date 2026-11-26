# Repository Guidelines (`pico-lab`)

## Git & Commits
- Never run `git push` unless explicitly instructed.
- Before creating any commit, inspect `assets/photos/` for images exceeding the size/dimension thresholds defined in `tools/resize_rules.md` (longest edge > 1200 px or oversized uncompressed files). If any image exceeds the threshold, optimize it according to `tools/resize_rules.md` and stage it via Git LFS before committing.
- Verify `git lfs status` confirms all user photos inside `assets/photos/` are tracked as LFS objects (`LFS: ...`), never standard Git blobs.
- Keep `assets/binaries/*.uf2` and `assets/schemes/*.svg` ignored via `.gitignore`.

## Directory Layout
- `experiments/`: MicroPython code organized in uniform folders without `.py` in the directory name (e.g., `00_test/00a_turn_on.py`), each with a concise `README.md`.
- `pages/`: Logseq Markdown notes (`contents.md` plus flat namespace files).
- `assets/photos/`: User lab measurement and wiring photos tracked by Git LFS.
- `utils/`: Standalone PC-side Python helper scripts and calculators (run via `uv` / `uvx`).
- `tools/`: Repo maintenance scripts and declarative agent specs (including `tools/resize_rules.md`).

## Logseq & Markdown Conventions
- The rules in this section (LaTeX formatting, decimal point, numbers with units, namespace filenames, asset paths, side-by-side photos) apply to `pages/` files only, because they are rendered by Logseq. Code inside `experiments/` and scripts inside `tools/`/`utils/` are exempt (e.g., `# I2C0 ..., 400 kHz` comments in code samples stay as-is).
- **Namespace filenames:** Logseq requires namespace pages to sit flat inside `pages/` using triple underscores (`___`) instead of subdirectories (e.g., `[[Exp/00 Test]]` maps to `pages/Exp___00 Test.md`). Keep `[[Prefix/Page Name]]` syntax inside Markdown links.
- **No formatting around LaTeX:** Never wrap inline LaTeX (`$...$`) inside Markdown bold (`**...**`) or italic (`*...*`) markers, including inside headings or table headers (e.g., write `**1. Red LED** ($V_f = 1.824\ \text{V}$)` or use `\mathbf{...}` inside math mode, never `**1. Red LED ($V_f = 1.824\ \text{V}$)**`).
- **Decimal point is a point, never a comma:** Always use `.` as the decimal separator in numbers (e.g., `$2.563\ \text{V}$`, `$3.3\ \text{V}$`, `$0.005\ \text{A}$`). Never use a comma as a decimal separator (`2,563`, `3,3`, `0,005` are wrong).
- **Numbers with units in LaTeX, not backticks:** Write example/measurement numbers with units as LaTeX with `\ \text{...}` (e.g., `$10\ \text{mA}$`, `$150\ \Omega$`), never as code spans (e.g., `` `150 Ω` ``, `` `10 mA` `` are wrong).
- **Asset paths:** From `pages/*.md`, reference photos with `../assets/photos/<filename>`.
- **Side-by-side photos:** Place paired measurement photos in a 2-column Markdown table indented under a single Logseq bullet block.

## Python & Tooling
- Prefer ephemeral execution via `uvx` or `uv run` with inline PEP 723 metadata instead of installing global packages.
- Target MicroPython on Raspberry Pi Pico / Pico 2 (`RP2040` / `RP2350`) for code inside `experiments/`.