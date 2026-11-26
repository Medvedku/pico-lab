tags:: #pico, #tooling, #codium

- ## What
	- MicroPico — VS Code / Codium extension for Raspberry Pi Pico boards running MicroPython.
	- Auto-completion, remote workspace, and REPL console integration.
	- Version 4.6.2, Apache-2.0, by paulober.
- ## Install in Codium
	- Codium uses Open VSX, not the Microsoft marketplace.
	- Search `pico-w-go` in Extensions, or open: [paulober.pico-w-go on Open VSX](https://open-vsx.org/vscode/item?itemName=paulober.pico-w-go)
	- ID: `paulober.pico-w-go`
	- Also listed in `.vscode/extensions.json`, so Codium prompts to install it for this repo.
- ## In this repo
	- Settings in `.vscode/settings.json`: `micropico.openOnStart`, MicroPython stubs from `~/.micropico-stubs/included`.
	- `.micropico` file in root marks this folder as a MicroPico project.
	- Firmware first: [[Setup/Reset Pico to Stock]] and `python3 tools/download.py pico pico2`.
- ## Links
	- [MicroPico site](https://micropico.paulober.dev)
	- [GitHub repo](https://github.com/paulober/MicroPico)
	- [Open VSX listing](https://open-vsx.org/vscode/item?itemName=paulober.pico-w-go)
