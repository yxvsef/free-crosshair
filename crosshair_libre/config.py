"""Configuración y presets de Crosshair Libre.

Este módulo no depende de la interfaz gráfica, así que se puede probar
con tests normales sin abrir ninguna ventana.
"""

from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path

SHAPES = ("cruz", "punto", "circulo", "cruz_punto", "aspa", "te")

_HEX_COLOR = re.compile(r"^#[0-9a-fA-F]{6}$")


def _clamp(value: int, minimum: int, maximum: int) -> int:
    return max(minimum, min(maximum, int(value)))


@dataclass
class CrosshairConfig:
    """Ajustes visuales de la mira. Solo dibuja: no toca el juego."""

    color: str = "#00ff41"
    shape: str = "cruz_punto"
    length: int = 14      # largo de cada brazo, en píxeles
    thickness: int = 3    # grosor de las líneas
    gap: int = 5          # hueco central entre brazos
    dot_size: int = 4     # tamaño del punto central
    circle_radius: int = 18
    outline: bool = True  # contorno oscuro para que se vea sobre fondos claros
    opacity: float = 1.0

    def validate(self) -> "CrosshairConfig":
        if not _HEX_COLOR.match(self.color):
            self.color = "#00ff41"
        if self.shape not in SHAPES:
            self.shape = "cruz_punto"
        self.length = _clamp(self.length, 2, 80)
        self.thickness = _clamp(self.thickness, 1, 12)
        self.gap = _clamp(self.gap, 0, 40)
        self.dot_size = _clamp(self.dot_size, 1, 20)
        self.circle_radius = _clamp(self.circle_radius, 4, 80)
        self.opacity = max(0.1, min(1.0, float(self.opacity)))
        return self

    def to_dict(self) -> dict:
        return asdict(self.validate())

    @classmethod
    def from_dict(cls, data: dict) -> "CrosshairConfig":
        known = {f for f in cls.__dataclass_fields__}  # type: ignore[attr-defined]
        clean = {k: v for k, v in (data or {}).items() if k in known}
        return cls(**clean).validate()


PRESETS: dict[str, CrosshairConfig] = {
    "Clásico verde": CrosshairConfig(
        color="#00ff41", shape="cruz_punto", length=14, thickness=3, gap=5, dot_size=4
    ),
    "Neón cian": CrosshairConfig(
        color="#00e5ff", shape="cruz", length=18, thickness=2, gap=7, dot_size=3
    ),
    "Sniper rojo": CrosshairConfig(
        color="#ff1744", shape="circulo", length=10, thickness=2, gap=4,
        dot_size=3, circle_radius=22,
    ),
    "Minimal blanco": CrosshairConfig(
        color="#ffffff", shape="punto", length=8, thickness=2, gap=3, dot_size=5
    ),
    "Rosa streamer": CrosshairConfig(
        color="#ff4fd8", shape="aspa", length=13, thickness=3, gap=6, dot_size=4
    ),
    "T táctica": CrosshairConfig(
        color="#ffd600", shape="te", length=15, thickness=3, gap=5, dot_size=3
    ),
}


def default_config_path() -> Path:
    return Path.home() / ".crosshair-libre.json"


def load_config(path: Path | None = None) -> CrosshairConfig:
    path = path or default_config_path()
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return CrosshairConfig()
    return CrosshairConfig.from_dict(data)


def save_config(config: CrosshairConfig, path: Path | None = None) -> Path:
    path = path or default_config_path()
    path.write_text(
        json.dumps(config.to_dict(), indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    return path


def segments_for(config: CrosshairConfig, center_x: int, center_y: int) -> list[tuple[int, int, int, int]]:
    """Devuelve las líneas (x1, y1, x2, y2) de la mira centrada en un punto.

    Función pura: sirve para dibujar y para testear la geometría.
    """
    cfg = config.validate()
    cx, cy, gap, length = center_x, center_y, cfg.gap, cfg.length
    lines: list[tuple[int, int, int, int]] = []

    if cfg.shape in ("cruz", "cruz_punto"):
        lines += [
            (cx - gap - length, cy, cx - gap, cy),   # izquierda
            (cx + gap, cy, cx + gap + length, cy),   # derecha
            (cx, cy - gap - length, cx, cy - gap),   # arriba
            (cx, cy + gap, cx, cy + gap + length),   # abajo
        ]
    elif cfg.shape == "aspa":
        d = gap
        e = gap + length
        lines += [
            (cx - e, cy - e, cx - d, cy - d),
            (cx + d, cy - d, cx + e, cy - e),
            (cx - e, cy + e, cx - d, cy + d),
            (cx + d, cy + d, cx + e, cy + e),
        ]
    elif cfg.shape == "te":
        # Sin brazo superior: deja ver la cabeza del objetivo.
        lines += [
            (cx - gap - length, cy, cx - gap, cy),
            (cx + gap, cy, cx + gap + length, cy),
            (cx, cy + gap, cx, cy + gap + length),
        ]
    return lines
