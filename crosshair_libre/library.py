"""Built-in crosshair library: pro-inspired CS2 / Valorant styles + community.

Every entry is an original recreation drawn by this app from plain numbers
(color, length, gap...). No game assets, logos or screenshots are used.
Pro entries are *approximate, pro-inspired* styles: players change their
settings often and this project is not affiliated with them or their teams.
"""

from __future__ import annotations

from dataclasses import dataclass

from .config import CrosshairConfig


@dataclass(frozen=True)
class Preset:
    id: str
    name: str
    game: str            # "CS2" | "Valorant" | "Community"
    author: str          # pro name (pro-inspired) or style author
    category: str        # "Pro" | "Minimal" | "Neon" | "Tactical" | "Fun"
    config: CrosshairConfig
    blurb: str = ""

    @property
    def search_text(self) -> str:
        return f"{self.name} {self.game} {self.author} {self.category}".lower()


def _p(pid, name, game, author, category, blurb="", **kw):
    kw.setdefault("show_dot", kw.get("shape", "cross_dot") in
                  ("cross_dot", "dot", "circle", "diamond"))
    kw.setdefault("show_circle", kw.get("shape") in ("circle", "cross_circle"))
    return Preset(pid, name, game, author, category,
                  CrosshairConfig(**kw).validate(), blurb)


GREEN, CYAN, WHITE = "#00ff41", "#00e5ff", "#ffffff"

LIBRARY: tuple[Preset, ...] = (
    # ---------------------------------------------------------- CS2 pros
    _p("cs-donk", "donk", "CS2", "donk", "Pro", "Tiny cyan cross, rifle-ready.",
       color=CYAN, shape="cross", length=7, thickness=1, gap=3, show_dot=False),
    _p("cs-zywoo", "ZywOo", "CS2", "ZywOo", "Pro", "Small cyan, calm and precise.",
       color=CYAN, shape="cross", length=8, thickness=1, gap=4, show_dot=False),
    _p("cs-s1mple", "s1mple", "CS2", "s1mple", "Pro", "Classic green, AWP friendly.",
       color=GREEN, shape="cross_dot", length=9, thickness=1, gap=4, dot_size=2),
    _p("cs-monesy", "m0NESY", "CS2", "m0NESY", "Pro", "White micro-cross.",
       color=WHITE, shape="cross", length=6, thickness=1, gap=3, show_dot=False),
    _p("cs-niko", "NiKo", "CS2", "NiKo", "Pro", "Green, slightly open gap.",
       color=GREEN, shape="cross", length=10, thickness=1, gap=5, show_dot=False),
    _p("cs-ropz", "ropz", "CS2", "ropz", "Pro", "Cyan dot-cross hybrid.",
       color=CYAN, shape="cross_dot", length=8, thickness=1, gap=4, dot_size=2),
    _p("cs-sh1ro", "sh1ro", "CS2", "sh1ro", "Pro", "Minimal green dot style.",
       color=GREEN, shape="cross_dot", length=6, thickness=1, gap=3, dot_size=3),
    _p("cs-jame", "Jame", "CS2", "Jame", "Pro", "Patient, wider gap.",
       color=GREEN, shape="cross", length=11, thickness=1, gap=6, show_dot=False),
    _p("cs-device", "device", "CS2", "device", "Pro", "Old-school green cross.",
       color=GREEN, shape="cross", length=12, thickness=1, gap=5, show_dot=False),
    _p("cs-kscerato", "KSCERATO", "CS2", "KSCERATO", "Pro", "Cyan, thick enough to track.",
       color=CYAN, shape="cross", length=9, thickness=2, gap=4, show_dot=False),
    _p("cs-frozen", "frozen", "CS2", "frozen", "Pro", "Ice-white small cross.",
       color="#e0f7fa", shape="cross_dot", length=7, thickness=1, gap=3, dot_size=2),
    _p("cs-twistzz", "Twistzz", "CS2", "Twistzz", "Pro", "Green, headshot height T feel.",
       color=GREEN, shape="t", length=9, thickness=1, gap=4, show_dot=False),
    # ------------------------------------------------------- Valorant pros
    _p("val-tenz", "TenZ", "Valorant", "TenZ", "Pro", "Cyan 1-4-2 style classic.",
       color=CYAN, shape="cross", length=11, thickness=2, gap=5, show_dot=False),
    _p("val-aspas", "aspas", "Valorant", "aspas", "Pro", "Green duelist cross.",
       color=GREEN, shape="cross", length=10, thickness=2, gap=5, show_dot=False),
    _p("val-demon1", "Demon1", "Valorant", "Demon1", "Pro", "White, almost a dot.",
       color=WHITE, shape="cross_dot", length=5, thickness=2, gap=3, dot_size=2),
    _p("val-yay", "yay", "Valorant", "yay", "Pro", "Cyan, disciplined and small.",
       color=CYAN, shape="cross", length=8, thickness=2, gap=4, show_dot=False),
    _p("val-scream", "ScreaM", "Valorant", "ScreaM", "Pro", "Green tap machine.",
       color=GREEN, shape="cross_dot", length=9, thickness=2, gap=4, dot_size=2),
    _p("val-derke", "Derke", "Valorant", "Derke", "Pro", "Cyan, entry-fragger size.",
       color=CYAN, shape="cross", length=12, thickness=2, gap=6, show_dot=False),
    _p("val-chronicle", "Chronicle", "Valorant", "Chronicle", "Pro", "White balanced cross.",
       color=WHITE, shape="cross", length=10, thickness=2, gap=5, show_dot=False),
    _p("val-alfajer", "Alfajer", "Valorant", "Alfajer", "Pro", "Green, sentinel steady.",
       color=GREEN, shape="cross_dot", length=8, thickness=2, gap=4, dot_size=3),
    _p("val-zmjjkk", "ZmjjKK", "Valorant", "ZmjjKK", "Pro", "Cyan Operator-ready.",
       color=CYAN, shape="cross_dot", length=7, thickness=2, gap=3, dot_size=2),
    _p("val-boaster", "Boaster", "Valorant", "Boaster", "Pro", "Yellow IGL cross.",
       color="#ffd600", shape="cross", length=11, thickness=2, gap=5, show_dot=False),
    _p("val-nats", "nAts", "Valorant", "nAts", "Pro", "Pink lurker cross.",
       color="#ff4fd8", shape="cross", length=9, thickness=2, gap=4, show_dot=False),
    _p("val-less", "Less", "Valorant", "Less", "Pro", "Green, tiny and deadly.",
       color=GREEN, shape="cross", length=7, thickness=2, gap=4, show_dot=False),
    # ------------------------------------------------------------ community
    _p("com-neon", "Neon Pulse", "Community", "Free Crosshair", "Neon",
       "Streamer pink X.", color="#ff4fd8", shape="x", length=13, thickness=3,
       gap=6, show_dot=False),
    _p("com-sakura", "Sakura", "Community", "Free Crosshair", "Fun",
       "Soft pink ring + dot.", color="#ff8fab", shape="circle", length=8,
       thickness=2, gap=4, dot_size=3, circle_radius=15),
    _p("com-void", "Void Ring", "Community", "Free Crosshair", "Minimal",
       "Purple ring, no arms.", color="#7c4dff", shape="circle", length=8,
       thickness=2, gap=4, dot_size=2, circle_radius=20),
    _p("com-solar", "Solar T", "Community", "Free Crosshair", "Tactical",
       "Yellow T, head visible.", color="#ffd600", shape="t", length=15,
       thickness=3, gap=5, show_dot=False),
    _p("com-ice", "Ice Shard", "Community", "Free Crosshair", "Neon",
       "Frozen cyan diamond.", color="#18ffff", shape="diamond", length=8,
       thickness=2, gap=4, dot_size=3, circle_radius=16),
    _p("com-toxic", "Toxic", "Community", "Free Crosshair", "Neon",
       "Acid green, big and bold.", color="#76ff03", shape="cross_dot",
       length=16, thickness=3, gap=6, dot_size=4),
    _p("com-royal", "Royal", "Community", "Free Crosshair", "Fun",
       "Violet cross + ring.", color="#b388ff", shape="cross_circle",
       length=12, thickness=2, gap=7, dot_size=3, circle_radius=18,
       show_dot=True),
    _p("com-mono", "Mono Dot", "Community", "Free Crosshair", "Minimal",
       "One white pixel army.", color=WHITE, shape="dot", length=6,
       thickness=2, gap=3, dot_size=5),
    _p("com-sniper", "Sniper Scope", "Community", "Free Crosshair", "Tactical",
       "Red ring for scoped games.", color="#ff1744", shape="circle",
       length=10, thickness=2, gap=4, dot_size=3, circle_radius=24),
    _p("com-ember", "Ember X", "Community", "Free Crosshair", "Fun",
       "Orange diagonal.", color="#ff9100", shape="x", length=12,
       thickness=3, gap=5, show_dot=False),
    _p("com-ghost", "Ghost", "Community", "Free Crosshair", "Minimal",
       "Barely-there white.", color=WHITE, shape="cross", length=14,
       thickness=1, gap=8, show_dot=False, opacity=0.75),
    _p("com-matrix", "Matrix", "Community", "Free Crosshair", "Tactical",
       "Terminal green classic.", color=GREEN, shape="cross_dot", length=14,
       thickness=2, gap=5, dot_size=3),
    # ------------------------------------------------- more CS2 pro-inspired
    _p("cs-b1t", "b1t", "CS2", "b1t", "Pro", "Compact green rifle cross.", color=GREEN, shape="cross", length=7, thickness=1, gap=3, show_dot=False),
    _p("cs-flamez", "flameZ", "CS2", "flameZ", "Pro", "Cyan cross with center dot.", color=CYAN, shape="cross_dot", length=8, thickness=1, gap=3, dot_size=2),
    _p("cs-xantares", "XANTARES", "CS2", "XANTARES", "Pro", "Bold green entry cross.", color=GREEN, shape="cross", length=10, thickness=2, gap=4, show_dot=False),
    _p("cs-aleksib", "Aleksib", "CS2", "Aleksib", "Pro", "Calm white IGL cross.", color=WHITE, shape="cross", length=9, thickness=1, gap=4, show_dot=False),
    _p("cs-broky", "broky", "CS2", "broky", "Pro", "Cyan AWP-friendly dot cross.", color=CYAN, shape="cross_dot", length=7, thickness=1, gap=4, dot_size=2),
    _p("cs-rain", "rain", "CS2", "rain", "Pro", "Classic green, wider arms.", color=GREEN, shape="cross", length=12, thickness=1, gap=4, show_dot=False),
    _p("cs-jl", "jL", "CS2", "jL", "Pro", "Small cyan clutch cross.", color=CYAN, shape="cross", length=6, thickness=1, gap=3, show_dot=False),
    _p("cs-w0nderful", "w0nderful", "CS2", "w0nderful", "Pro", "White micro dot hybrid.", color=WHITE, shape="cross_dot", length=6, thickness=1, gap=3, dot_size=2),
    _p("cs-torzsi", "torzsi", "CS2", "torzsi", "Pro", "Green scoped-rifle balance.", color=GREEN, shape="cross_dot", length=8, thickness=1, gap=5, dot_size=2),
    _p("cs-xertion", "xertioN", "CS2", "xertioN", "Pro", "Cyan aggressive cross.", color=CYAN, shape="cross", length=9, thickness=2, gap=3, show_dot=False),
    _p("cs-spinx", "Spinx", "CS2", "Spinx", "Pro", "Yellow-green precision cross.", color="#ccff00", shape="cross", length=8, thickness=1, gap=4, show_dot=False),
    _p("cs-stavn", "stavn", "CS2", "stavn", "Pro", "Minimal white T style.", color=WHITE, shape="t", length=8, thickness=1, gap=4, show_dot=False),
    # ---------------------------------------------- Valorant fun / creative
    _p("val-tiny-diamond", "Tiny Diamond", "Valorant", "Free Crosshair", "Fun", "Small diamond frame.", color=CYAN, shape="diamond", length=4, thickness=2, gap=2, dot_size=2, circle_radius=9),
    _p("val-windmill", "Windmill", "Valorant", "Free Crosshair", "Fun", "Diagonal spinner feel.", color="#ffd600", shape="x", length=14, thickness=3, gap=7, show_dot=True, dot_size=3),
    _p("val-starlight", "Starlight", "Valorant", "Free Crosshair", "Fun", "Filled star reticle.", color="#ffd600", shape="star", length=6, thickness=2, gap=2, show_dot=False, circle_radius=15),
    _p("val-flower", "Flower", "Valorant", "Free Crosshair", "Fun", "Six soft petals.", color="#ff8fab", shape="flower", length=6, thickness=2, gap=2, dot_size=3, circle_radius=17),
    _p("val-arrow-frame", "Arrow Frame", "Valorant", "Free Crosshair", "Fun", "Four arrows point home.", color=GREEN, shape="arrows", length=9, thickness=3, gap=6, show_dot=True, dot_size=2),
    _p("val-snowflake", "Snowflake", "Valorant", "Free Crosshair", "Fun", "Ice-blue diagonal crystal.", color="#b3e5fc", shape="x", length=16, thickness=2, gap=4, show_dot=True, dot_size=3),
    _p("val-heart", "Heart", "Valorant", "Free Crosshair", "Fun", "Pink heart, casual queues.", color="#ff4fd8", shape="heart", length=6, thickness=2, gap=2, show_dot=False, circle_radius=16),
    _p("val-square", "Rounded Square", "Valorant", "Free Crosshair", "Minimal", "Clean square frame.", color=WHITE, shape="square", length=5, thickness=2, gap=3, dot_size=2, circle_radius=13),
    _p("val-orbit", "Orbit Wheel", "Valorant", "Free Crosshair", "Fun", "Ring with orbiting arms.", color="#7c4dff", shape="cross_circle", length=7, thickness=2, gap=13, dot_size=2, circle_radius=15, show_dot=True),
    _p("val-exclamation", "Exclamation", "Valorant", "Free Crosshair", "Fun", "T shape with a loud dot.", color="#ff9100", shape="t", length=13, thickness=4, gap=5, show_dot=True, dot_size=5),
    _p("val-chevron", "Cursor Chevron", "Valorant", "Free Crosshair", "Tactical", "Chevrons close on target.", color=CYAN, shape="chevron", length=9, thickness=2, gap=5, show_dot=True, dot_size=2),
    _p("val-smiley", "Smiley", "Valorant", "Free Crosshair", "Fun", "Friendly face reticle.", color="#ffd600", shape="smiley", length=6, thickness=2, gap=2, show_dot=False, circle_radius=17),
    # ------------------------------------------- community micro / frames
    _p("com-pixel-dot", "Pixel Dot", "Community", "Free Crosshair", "Minimal", "One tiny center dot.", color=GREEN, shape="dot", length=0, thickness=0.5, gap=0, dot_size=1, outline=False),
    _p("com-hairline", "Hairline", "Community", "Free Crosshair", "Minimal", "Quarter-pixel thin arms.", color=WHITE, shape="cross", length=9, thickness=0.5, gap=3, show_dot=False, outline=False),
    _p("com-micro-cross", "Micro Cross", "Community", "Free Crosshair", "Minimal", "Mega-small ranked cross.", color=CYAN, shape="cross", length=3, thickness=1, gap=2, show_dot=False),
    _p("com-needle", "Needle", "Community", "Free Crosshair", "Tactical", "Long, thin, exact.", color=GREEN, shape="cross_dot", length=18, thickness=0.5, gap=5, dot_size=1, outline=False),
    _p("com-ghost-dot", "Ghost Dot", "Community", "Free Crosshair", "Minimal", "Barely visible dot.", color=WHITE, shape="dot", length=0, thickness=0.5, gap=0, dot_size=2, opacity=0.65, outline=False),
    _p("com-brackets", "Brackets", "Community", "Free Crosshair", "Tactical", "Corner brackets frame heads.", color=CYAN, shape="brackets", length=10, thickness=2, gap=8, show_dot=True, dot_size=2),
    _p("com-corner-frame", "Corner Frame", "Community", "Free Crosshair", "Minimal", "Wide quiet frame.", color=WHITE, shape="brackets", length=14, thickness=1, gap=12, show_dot=False),
    _p("com-chevron-pro", "Chevron Pro", "Community", "Free Crosshair", "Tactical", "Tight inward chevrons.", color=GREEN, shape="chevron", length=7, thickness=2, gap=4, show_dot=False),
    _p("com-square-halo", "Square Halo", "Community", "Free Crosshair", "Neon", "Violet square halo.", color="#b388ff", shape="square", length=5, thickness=2, gap=3, dot_size=3, circle_radius=18),
    _p("com-mini-ring", "Mini Ring", "Community", "Free Crosshair", "Minimal", "Tiny ring, clear center.", color=CYAN, shape="circle", length=4, thickness=1, gap=2, dot_size=1, circle_radius=7),
    _p("com-plus-block", "Plus Block", "Community", "Free Crosshair", "Fun", "Chunky plus sign.", color="#ff1744", shape="cross", length=7, thickness=6, gap=0, show_dot=False),
    _p("com-ultra-tiny", "Ultra Tiny", "Community", "Free Crosshair", "Minimal", "Smallest useful cross.", color=GREEN, shape="cross_dot", length=2, thickness=0.5, gap=1, dot_size=1, outline=False),
)

BY_ID = {p.id: p for p in LIBRARY}
GAMES = ("All", "CS2", "Valorant", "Community")
CATEGORIES = ("All", "Pro", "Minimal", "Neon", "Tactical", "Fun")


def search(query: str = "", game: str = "All", category: str = "All",
           favorites: set[str] | None = None,
           only_favorites: bool = False) -> list[Preset]:
    q = query.strip().lower()
    out = []
    for preset in LIBRARY:
        if game != "All" and preset.game != game:
            continue
        if category != "All" and preset.category != category:
            continue
        if only_favorites and preset.id not in (favorites or set()):
            continue
        if q and q not in preset.search_text:
            continue
        out.append(preset)
    return out
