# Free Crosshair 🎯

**Pro crosshair gallery, designer and overlay for CS2, Valorant and any game without a crosshair — 100% free, no account, no ads.**

![Free Crosshair gallery](preview.png)

Why pay a subscription for a dot in the middle of your screen? Pick a pro
style, star your favorites, design your own, import a code — done.

## Features

- **▦ Pro gallery** — 72 built-in crosshairs: 24 CS2 pro-inspired styles
  (donk, ZywOo, s1mple, m0NESY, NiKo, ropz…), 24 Valorant pro-inspired/fun styles
  (TenZ, aspas, Demon1, yay, ScreaM, Derke…) and 24 community styles.
  Search, filter by game (CS2 / Valorant / Community) and category
  (Pro / Minimal / Neon / Tactical / Fun), one-click **Apply**.
- **★ Favorites** — star any crosshair; `F9` cycles your favorites in game.
- **✎ Designer** — create your own: 16 shapes (cross, dot, ring, X,
  T-style, diamond, square, brackets, chevron, arrows, heart, star,
  flower, smiley…), color palette + custom color, and quarter-pixel
  sliders down to mega-small sizes (0 length, 0.25 thickness, 0.5 dot).
  The preview is locked to the exact middle pixel, with center guides
  and zoom, on dark / light / map / checker backgrounds.
- **♥ My Crosshairs** — save your designs with a name, edit, duplicate
  and delete them. Everything persists between sessions.
- **⇄ Import / Export codes** — paste a **Valorant profile code**
  (`0;P;c;5;0l;4;0o;2…`), **CS2 console commands**
  (`cl_crosshairsize 2; cl_crosshairgap -3; …`) or a Free Crosshair share
  code; the format is auto-detected. Export your current crosshair in all
  three formats to use it in game or share it with friends. You can
  also load an HTTPS JSON catalog/API (`[{"name": "...", "code": "..."}]`).
  The big crosshair databases publish no documented public API, so the
  app links to them for manual code copying instead of scraping them.
- **Overlay** — transparent, always-on-top, centered, click-through on
  Windows, adjustable size and position offset. `F8` show/hide.
  Global hotkeys with the optional `pynput` package.

> Pro styles are **approximate recreations** drawn from plain numbers
> (color, length, gap…). Players change their settings often, and this
> project is not affiliated with any player, team or game publisher.
> No game assets are used anywhere.

## Quick start

Requires Python 3.10+. No mandatory dependencies (uses `tkinter`, which
ships with Python).

```bash
git clone https://github.com/yxvsef/free-crosshair.git
cd free-crosshair
python main.py
```

Or as a module: `python -m crosshair_libre`

Optional global hotkeys (F8/F9 while in game):

```bash
pip install pynput
```

## Fair play

This only **draws** a crosshair on your screen — the equivalent of a dot
stuck on your monitor:

- ❌ No game-memory reading, no player APIs
- ❌ No aim assist, no automation, no injection

⚠️ Some competitive games still ban external overlays. Check your game's
rules and use it where allowed (games without a crosshair, casual modes,
practice, streaming).

## Project structure

```
free-crosshair/
├── main.py                    # quick entry point: python main.py
├── preview.png                # gallery screenshot
├── crosshair_libre/
│   ├── app.py                 # dark pro UI: gallery, designer, overlay
│   ├── library.py             # 72 built-in pro/community presets
│   ├── config.py              # crosshair model + geometry (pure logic)
│   ├── codes.py               # Valorant / CS2 / share-code import-export
│   ├── online.py              # optional HTTPS JSON catalog import
│   └── storage.py             # favorites + your designs (JSON, migrates v1)
└── tests/
    └── test_config.py         # 15 tests, no GUI needed
```

## Tests

```bash
python -m unittest discover -s tests   # or: pytest
```

## License

[MIT](LICENSE) — use it, copy it, improve it, share it for free.
