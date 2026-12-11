"""Generate docs/architecture.png (architecture diagram shown in the README).

Requires Pillow and the DejaVu fonts (installed by default on most Linux systems):
    python docs/make_architecture.py
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

S = 2  # render at 2x for a crisp image
W, H = 960, 515
FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
OUT = Path(__file__).with_name("architecture.png")

INK, TEXT, MUTED, ARROW = "#1f2937", "#374151", "#6b7280", "#475569"

img = Image.new("RGB", (W * S, H * S), "white")
d = ImageDraw.Draw(img)


def font(size, bold=False, mono=False):
    name = "DejaVuSans" + ("Mono" if mono else "") + ("-Bold" if bold else "") + ".ttf"
    return ImageFont.truetype(str(FONT_DIR / name), size * S)


def box(x, y, w, h, fill, outline, r=8, width=1.5):
    d.rounded_rectangle([x * S, y * S, (x + w) * S, (y + h) * S], radius=r * S,
                        fill=fill, outline=outline, width=round(width * S))


def dashed_box(x, y, w, h, fill, outline, r=14, dash=7, gap=5):
    d.rounded_rectangle([x * S, y * S, (x + w) * S, (y + h) * S], radius=r * S, fill=fill)
    lw = round(1.5 * S)
    for (x1, y1, x2, y2) in [(x + r, y, x + w - r, y), (x + r, y + h, x + w - r, y + h),
                             (x, y + r, x, y + h - r), (x + w, y + r, x + w, y + h - r)]:
        length = max(abs(x2 - x1), abs(y2 - y1))
        pos = 0
        while pos < length:
            end = min(pos + dash, length)
            if x1 == x2:
                d.line([x1 * S, (y1 + pos) * S, x1 * S, (y1 + end) * S], fill=outline, width=lw)
            else:
                d.line([(x1 + pos) * S, y1 * S, (x1 + end) * S, y1 * S], fill=outline, width=lw)
            pos += dash + gap
    for (cx, cy, start) in [(x + r, y + r, 180), (x + w - r, y + r, 270),
                            (x + w - r, y + h - r, 0), (x + r, y + h - r, 90)]:
        d.arc([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], start, start + 90,
              fill=outline, width=lw)


def arrow(x1, y1, x2, y2):
    d.line([x1 * S, y1 * S, x2 * S, y2 * S], fill=ARROW, width=round(1.5 * S))
    if x1 == x2:  # vertical
        sign = 1 if y2 > y1 else -1
        pts = [(x2, y2), (x2 - 4, y2 - 8 * sign), (x2 + 4, y2 - 8 * sign)]
    else:
        sign = 1 if x2 > x1 else -1
        pts = [(x2, y2), (x2 - 8 * sign, y2 - 4), (x2 - 8 * sign, y2 + 4)]
    d.polygon([(px * S, py * S) for px, py in pts], fill=ARROW)


def text(x, y, s, size=12, bold=False, mono=False, fill=TEXT, anchor="ms", max_width=None):
    f = font(size, bold, mono)
    if max_width is not None:
        width = d.textlength(s, font=f) / S
        assert width <= max_width, f"text too wide ({width:.0f} > {max_width}): {s!r}"
    d.text((x * S, y * S), s, font=f, fill=fill, anchor=anchor)


def runs(x, y, parts, size, fill):
    """Left-aligned text made of (string, bold, mono) runs."""
    for s, bold, mono in parts:
        f = font(size, bold, mono)
        d.text((x * S, y * S), s, font=f, fill=fill, anchor="ls")
        x += d.textlength(s, font=f) / S


text(30, 40, "ml_model_package — du paquet Python à l'API conteneurisée", 20, bold=True, fill=INK, anchor="ls")

# Client
box(10, 115, 110, 120, "#eef2ff", "#6366f1", r=10)
text(65, 158, "Client", 15, bold=True, fill=INK, max_width=100)
text(65, 184, "curl, script,", 12, max_width=100)
text(65, 201, "navigateur", 12, max_width=100)

# Docker container (drawn before the arrows that cross its border)
dashed_box(230, 62, 700, 308, "#f0f9ff", "#0ea5e9")
runs(250, 92, [("Conteneur Docker", True, False), (" · python:3.12-slim · utilisateur non root", False, False)],
     14, "#0c4a6e")

# Request / response (labels stay left of the container border at x=230)
arrow(120, 145, 253, 145)
text(174, 137, "requête HTTP", 12, max_width=100)
arrow(255, 190, 122, 190)
text(174, 207, "réponse JSON", 12, max_width=100)

# Gunicorn
box(255, 110, 160, 95, "white", "#64748b", width=1.2)
text(335, 150, "Gunicorn", 15, bold=True, fill=INK, max_width=150)
text(335, 174, "2 workers · port 5000", 12, max_width=150)
arrow(415, 157, 443, 157)

# Flask
box(445, 110, 460, 95, "white", "#64748b", width=1.2)
text(675, 139, "Flask · app.py", 15, bold=True, fill=INK, max_width=440)
text(675, 163, "/process · /classification/process · /regression/process", 12, mono=True, max_width=445)
text(675, 186, "valide les paramètres (bornes, type de problème), sinon 400", 12, max_width=445)
arrow(675, 205, 675, 228)

# Package
box(255, 230, 650, 120, "#fff7ed", "#f97316", width=1.2)
runs(275, 255, [("ml_model_package", True, True), (" (installé avec pip)", False, False)], 14, "#7c2d12")
steps = [("generate", "données synthétiques"), ("statistics", "moyennes, corrélations"),
         ("learn", "LDA, régression, OLS"), ("predict", "10 nouveaux points")]
for i, (name, note) in enumerate(steps):
    x = 275 + 160 * i
    box(x, 270, 130, 40, "white", "#fb923c", r=20, width=1)
    text(x + 65, 295, name, 14, mono=True, fill=INK, max_width=120)
    text(x + 65, 332, note, 12, fill=MUTED, max_width=155)
    if i:
        arrow(x - 30, 290, x - 2, 290)

# Build and CI
text(30, 398, "Construction et intégration continue", 13, fill=MUTED, anchor="ls")
build = [(30, 170, "setup.py + src/", True), (230, 230, "pip install .  ·  sdist .tar.gz", False),
         (490, 210, "docker build → image", False)]
for i, (x, w, label, mono) in enumerate(build):
    box(x, 410, w, 50, "#f8fafc", "#94a3b8", width=1)
    text(x + w / 2, 440, label, 13, mono=mono, fill=INK, max_width=w - 10)
    if i:
        arrow(x - 30, 435, x - 2, 435)
arrow(595, 410, 595, 373)

box(730, 410, 200, 85, "#f0fdf4", "#22c55e", width=1)
text(830, 434, "GitHub Actions", 14, bold=True, fill="#14532d", max_width=190)
text(830, 456, "ruff · pytest (3.10 à 3.13)", 12, max_width=190)
text(830, 476, "docker build + appels HTTP", 12, max_width=190)

img.save(OUT, optimize=True)
print(f"wrote {OUT} ({img.width}x{img.height})")
