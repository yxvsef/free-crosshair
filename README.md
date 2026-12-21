# Free Crosshair — Free Customizable Python Crosshair Overlay for FPS Games

A free, customizable crosshair overlay built with Python and Tkinter for FPS games such as Valorant and CS2. Adjust the crosshair color, size, thickness, gap, dot and opacity to match your play style.

## Features

- **Free crosshair overlay** — no account and no paywall
- **Customizable** — color, size, thickness, gap, center dot and opacity
- **Presets** — ready-made styles inspired by popular FPS games
- **Lightweight Python app** — uses `tkinter`, which ships with Python
- **Hotkeys** — `F8` toggles the crosshair, `F9` toggles the control panel

## How to use

Requirements: Python 3.10 or newer. No required dependencies (it uses `tkinter`, which comes with Python).

```bash
git clone https://github.com/yxvsef/free-crosshair.git
cd free-crosshair
python main.py
```

### Global hotkeys (optional)

By default, `F8` / `F9` work while the control panel is focused. To make them work **inside your game**, install `pynput`:

```bash
pip install pynput
```

Then restart the app. Nothing else to configure.

## Project structure

```
free-crosshair/
├── main.py          # entry point
├── pyproject.toml   # project metadata
├── README.md
└── LICENSE          # MIT license
```

## Tests

```bash
pip install pytest
pytest
```

## Contributing ideas

- [ ] Save your own named presets
- [ ] Import/export crosshair codes
- [ ] Second monitor / custom position support
- [ ] Package as an `.exe` for users without Python
- [ ] Translations

Contributions are welcome: open an *issue* or a *pull request*.

## License

[MIT](LICENSE) — use it, copy it, improve it and share it for free.
