"""Crosshair Libre: mira visual transparente, siempre encima.

Solo dibuja una mira en el centro de la pantalla. No lee memoria del
juego, no usa APIs de jugadores, no automatiza nada y no da ventaja
de puntería asistida: es el equivalente a pegar un punto en el monitor,
pero bonito y personalizable.

Hotkeys:
    F8  mostrar / ocultar la mira
    F9  siguiente preset

El hotkey global funciona si está instalado ``pynput`` (opcional).
Sin él, F8/F9 funcionan cuando el panel de control tiene el foco.
"""

from __future__ import annotations

import sys
import tkinter as tk
from tkinter import colorchooser, ttk

from .config import PRESETS, SHAPES, CrosshairConfig, load_config, save_config, segments_for

TRANSPARENT = "#010203"  # color centinela que se vuelve transparente en Windows
OVERLAY_SIZE = 320       # ventana cuadrada centrada; la mira va en el centro

SHAPE_LABELS = {
    "cruz": "Cruz",
    "punto": "Solo punto",
    "circulo": "Círculo + punto",
    "cruz_punto": "Cruz + punto",
    "aspa": "Aspa (X)",
    "te": "T (sin brazo arriba)",
}


def _make_click_through(window: tk.Tk) -> None:
    """En Windows, los clics atraviesan la ventana de la mira."""
    if sys.platform != "win32":
        return
    try:
        import ctypes

        hwnd = ctypes.windll.user32.GetParent(window.winfo_id())
        style = ctypes.windll.user32.GetWindowLongW(hwnd, -20)  # GWL_EXSTYLE
        # WS_EX_LAYERED | WS_EX_TRANSPARENT | WS_EX_TOOLWINDOW
        ctypes.windll.user32.SetWindowLongW(hwnd, -20, style | 0x80000 | 0x20 | 0x80)
    except Exception:
        pass  # si falla, la mira sigue viéndose; solo no será click-through


class CrosshairApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.config: CrosshairConfig = load_config()
        self.visible = True
        self._preset_names = list(PRESETS)
        self._preset_index = 0

        self._build_overlay()
        self._build_panel()
        self._bind_keys()
        self._start_global_hotkeys()
        self.redraw()

    # ------------------------------------------------------------------ UI
    def _build_overlay(self) -> None:
        overlay = tk.Toplevel(self.root)
        overlay.overrideredirect(True)          # sin bordes ni barra de título
        overlay.attributes("-topmost", True)    # siempre encima
        screen_w = overlay.winfo_screenwidth()
        screen_h = overlay.winfo_screenheight()
        x = (screen_w - OVERLAY_SIZE) // 2
        y = (screen_h - OVERLAY_SIZE) // 2
        overlay.geometry(f"{OVERLAY_SIZE}x{OVERLAY_SIZE}+{x}+{y}")
        overlay.configure(bg=TRANSPARENT)
        try:
            overlay.attributes("-transparentcolor", TRANSPARENT)  # Windows
        except tk.TclError:
            try:
                overlay.attributes("-alpha", 0.9)  # otros sistemas
            except tk.TclError:
                pass
        self.overlay = overlay
        self.canvas = tk.Canvas(
            overlay, width=OVERLAY_SIZE, height=OVERLAY_SIZE,
            bg=TRANSPARENT, highlightthickness=0,
        )
        self.canvas.pack()
        overlay.update_idletasks()
        _make_click_through(overlay)

    def _build_panel(self) -> None:
        root = self.root
        root.title("Crosshair Libre")
        root.resizable(False, False)
        frame = ttk.Frame(root, padding=12)
        frame.grid(sticky="nsew")

        ttk.Label(frame, text="Mira gratis para tus juegos", font=("Segoe UI", 12, "bold")).grid(
            row=0, column=0, columnspan=3, sticky="w", pady=(0, 8)
        )

        # Presets
        ttk.Label(frame, text="Preset:").grid(row=1, column=0, sticky="w")
        self.preset_var = tk.StringVar(value=self._preset_names[0])
        preset_box = ttk.Combobox(
            frame, textvariable=self.preset_var, values=self._preset_names,
            state="readonly", width=22,
        )
        preset_box.grid(row=1, column=1, columnspan=2, sticky="ew")
        preset_box.bind("<<ComboboxSelected>>", lambda _e: self.apply_preset(self.preset_var.get()))

        # Forma
        ttk.Label(frame, text="Forma:").grid(row=2, column=0, sticky="w")
        self.shape_var = tk.StringVar(value=SHAPE_LABELS[self.config.shape])
        shape_box = ttk.Combobox(
            frame, textvariable=self.shape_var,
            values=[SHAPE_LABELS[s] for s in SHAPES], state="readonly", width=22,
        )
        shape_box.grid(row=2, column=1, columnspan=2, sticky="ew")
        shape_box.bind("<<ComboboxSelected>>", lambda _e: self._on_shape())

        # Color
        ttk.Label(frame, text="Color:").grid(row=3, column=0, sticky="w")
        self.color_button = tk.Button(
            frame, text=self.config.color, bg=self.config.color,
            command=self._pick_color, width=14,
        )
        self.color_button.grid(row=3, column=1, sticky="ew")
        ttk.Button(frame, text="Elegir…", command=self._pick_color).grid(row=3, column=2)

        # Deslizadores
        self._sliders: dict[str, tk.IntVar] = {}
        rows = [
            ("length", "Largo", 2, 60),
            ("thickness", "Grosor", 1, 10),
            ("gap", "Hueco central", 0, 30),
            ("dot_size", "Punto", 1, 16),
            ("circle_radius", "Radio círculo", 4, 60),
        ]
        row = 4
        for key, label, low, high in rows:
            ttk.Label(frame, text=f"{label}:").grid(row=row, column=0, sticky="w")
            var = tk.IntVar(value=getattr(self.config, key))
            self._sliders[key] = var
            scale = ttk.Scale(
                frame, from_=low, to=high, variable=var, orient="horizontal",
                command=lambda _v, k=key: self._on_slider(k),
            )
            scale.grid(row=row, column=1, columnspan=2, sticky="ew")
            row += 1

        self.outline_var = tk.BooleanVar(value=self.config.outline)
        ttk.Checkbutton(
            frame, text="Contorno oscuro", variable=self.outline_var,
            command=self._on_outline,
        ).grid(row=row, column=0, columnspan=3, sticky="w", pady=(6, 0))
        row += 1

        ttk.Button(frame, text="Mostrar / ocultar (F8)", command=self.toggle).grid(
            row=row, column=0, columnspan=3, sticky="ew", pady=(8, 0)
        )
        row += 1
        ttk.Label(
            frame,
            text="F8: mostrar/ocultar · F9: siguiente preset\n"
                 "Solo es una mira visual: no toca el juego.",
            foreground="#666666",
        ).grid(row=row, column=0, columnspan=3, sticky="w", pady=(8, 0))

        root.protocol("WM_DELETE_WINDOW", self.close)

    # -------------------------------------------------------------- acciones
    def _sync_panel(self) -> None:
        self.shape_var.set(SHAPE_LABELS[self.config.shape])
        self.color_button.configure(text=self.config.color, bg=self.config.color)
        for key, var in self._sliders.items():
            var.set(getattr(self.config, key))
        self.outline_var.set(self.config.outline)

    def _changed(self) -> None:
        self.config.validate()
        save_config(self.config)
        self.redraw()

    def apply_preset(self, name: str) -> None:
        preset = PRESETS.get(name)
        if preset is None:
            return
        self._preset_index = self._preset_names.index(name)
        # Copia para no mutar el preset original al tocar deslizadores.
        self.config = CrosshairConfig.from_dict(preset.to_dict())
        self.preset_var.set(name)
        self._sync_panel()
        self._changed()

    def next_preset(self) -> None:
        self._preset_index = (self._preset_index + 1) % len(self._preset_names)
        self.apply_preset(self._preset_names[self._preset_index])

    def toggle(self) -> None:
        self.visible = not self.visible
        if self.visible:
            self.overlay.deiconify()
            self.overlay.attributes("-topmost", True)
        else:
            self.overlay.withdraw()

    def _on_shape(self) -> None:
        label = self.shape_var.get()
        self.config.shape = next(k for k, v in SHAPE_LABELS.items() if v == label)
        self._changed()

    def _on_slider(self, key: str) -> None:
        setattr(self.config, key, int(self._sliders[key].get()))
        self._changed()

    def _on_outline(self) -> None:
        self.config.outline = bool(self.outline_var.get())
        self._changed()

    def _pick_color(self) -> None:
        _rgb, hex_color = colorchooser.askcolor(
            color=self.config.color, title="Color de la mira", parent=self.root
        )
        if hex_color:
            self.config.color = hex_color
            self._sync_panel()
            self._changed()

    # --------------------------------------------------------------- dibujo
    def redraw(self) -> None:
        canvas = self.canvas
        canvas.delete("all")
        cfg = self.config
        center = OVERLAY_SIZE // 2

        def draw_pass(color: str, extra: int) -> None:
            width = cfg.thickness + extra
            for x1, y1, x2, y2 in segments_for(cfg, center, center):
                canvas.create_line(x1, y1, x2, y2, fill=color, width=width,
                                   capstyle=tk.PROJECTING)
            if cfg.shape == "circulo":
                r = cfg.circle_radius
                canvas.create_oval(center - r, center - r, center + r, center + r,
                                   outline=color, width=width)
            if cfg.shape in ("punto", "circulo", "cruz_punto"):
                r = max(1, (cfg.dot_size + extra) // 2)
                canvas.create_oval(center - r, center - r, center + r, center + r,
                                   fill=color, outline=color)

        if cfg.outline:
            draw_pass("#000000", 2)
        draw_pass(cfg.color, 0)
        try:
            self.overlay.attributes("-alpha", cfg.opacity)
        except tk.TclError:
            pass

    # -------------------------------------------------------------- hotkeys
    def _bind_keys(self) -> None:
        self.root.bind_all("<F8>", lambda _e: self.toggle())
        self.root.bind_all("<F9>", lambda _e: self.next_preset())

    def _start_global_hotkeys(self) -> None:
        """Hotkey global opcional con pynput; sin él, no pasa nada."""
        try:
            from pynput import keyboard
        except ImportError:
            return

        def on_press(key) -> None:  # se ejecuta en otro hilo: usar after()
            if key == keyboard.Key.f8:
                self.root.after(0, self.toggle)
            elif key == keyboard.Key.f9:
                self.root.after(0, self.next_preset)

        listener = keyboard.Listener(on_press=on_press, daemon=True)
        listener.start()
        self._listener = listener

    def close(self) -> None:
        save_config(self.config)
        self.root.destroy()


def main() -> None:
    root = tk.Tk()
    CrosshairApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
