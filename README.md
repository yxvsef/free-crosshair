# Crosshair Libre 🎯

Una mira (crosshair) gratuita y de código abierto para tus juegos.
Sin suscripciones, sin cuentas, sin anuncios. Solo una mira bonita
en el centro de tu pantalla, como debe ser.

> ¿Por qué pagar por un punto en la pantalla? Exacto. Por eso existe esto.

## Qué hace

- 🖥️ **Overlay transparente siempre encima**, centrado en tu pantalla.
- 🖱️ **Click-through en Windows**: los clics atraviesan la mira.
- 🎨 **Personalizable**: color, forma, largo, grosor, hueco central,
  tamaño del punto, radio del círculo y contorno oscuro.
- ✨ **6 presets** listos: Clásico verde, Neón cian, Sniper rojo,
  Minimal blanco, Rosa streamer y T táctica.
- ⌨️ **Hotkeys**: `F8` mostrar/ocultar, `F9` siguiente preset.
- 💾 Guarda tu configuración automáticamente.

Formas disponibles: cruz, solo punto, círculo + punto, cruz + punto,
aspa (X) y T (sin brazo superior, para ver la cabeza del objetivo).

## Qué NO hace

Esto es **solo una mira visual**, como pegar un punto en el monitor:

- ❌ No lee la memoria del juego ni usa APIs de jugadores.
- ❌ No es un aimbot ni asiste la puntería.
- ❌ No automatiza disparos ni movimientos.
- ❌ No inyecta código en ningún proceso.

⚠️ Aun así, **revisa las normas de tu juego**: algunos títulos
competitivos prohíben cualquier overlay externo. Úsalo donde esté
permitido (juegos sin mira propia, modos casuales, práctica, etc.).

## Cómo usarlo

Requisitos: Python 3.10 o superior. Sin dependencias obligatorias
(usa `tkinter`, que viene con Python).

```bash
git clone https://github.com/TU-USUARIO/crosshair-libre.git
cd crosshair-libre
python main.py
```

También puedes lanzarlo como módulo:

```bash
python -m crosshair_libre
```

### Hotkey global (opcional)

Por defecto, `F8`/`F9` funcionan con el panel de control enfocado.
Para que funcionen **dentro del juego**, instala `pynput`:

```bash
pip install pynput
```

Y vuelve a abrir la app. Nada más que configurar.

## Estructura del proyecto

```
crosshair-libre/
├── main.py                  # entrada rápida
├── crosshair_libre/
│   ├── app.py               # overlay + panel de control (tkinter)
│   └── config.py            # configuración, presets y geometría
└── tests/
    └── test_config.py       # tests sin interfaz gráfica
```

## Tests

```bash
pip install pytest
pytest
```

## Ideas para contribuir

- [ ] Guardar presets propios con nombre
- [ ] Importar/exportar códigos de mira
- [ ] Segundo monitor / posición personalizada
- [ ] Empaquetar como `.exe` para quien no tenga Python
- [ ] Traducciones (EN / FR / العربية)

Las contribuciones son bienvenidas: abre un *issue* o un *pull request*.

## Licencia

[MIT](LICENSE) — úsalo, cópialo, mejóralo y compártelo gratis.
