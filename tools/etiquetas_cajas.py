#!/usr/bin/env python3
"""Hoja carta con carátulas cuadradas (4,5 cm) del logo para recortar y pegar en cajas.

Uso:  python3 tools/etiquetas_cajas.py [--lado 45]     # lado en mm
Crea etiquetas/etiquetas-cajas.pdf: página 1 fondo crema, página 2 fondo azul.
Imprimir al 100 % (sin "ajustar a la página"). Necesita Google Chrome.
"""
import argparse
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
EMB = (ROOT / "emblema" / "emblema-rial-arte-2000px-transparente.png").as_uri()
ap = argparse.ArgumentParser()
ap.add_argument("--lado", type=float, default=45)
L = ap.parse_args().lado
GAP, PW, PH = 7.0, 215.9, 279.4            # separación entre cuadros y hoja carta (mm)
cols = int((PW - 10 + GAP) // (L + GAP))
rows = int((PH - 10 + GAP) // (L + GAP))
ox, oy = (PW - (cols * L + (cols - 1) * GAP)) / 2, (PH - (rows * L + (rows - 1) * GAP)) / 2


def pagina(clase):
    t = ""
    for r in range(rows):
        for c in range(cols):
            x, y = ox + c * (L + GAP), oy + r * (L + GAP)
            t += (f'<div class="t {clase}" style="left:{x}mm;top:{y}mm"><img src="{EMB}" alt="">'
                  f'<b>Rial Arte</b><i>hecho a mano</i></div>')
            # marcas de corte en las 4 esquinas, en el espacio entre cuadros
            for dx in (0, L):
                for dy in (0, L):
                    px, py = x + dx, y + dy
                    sx = -1 if dx == 0 else 1
                    sy = -1 if dy == 0 else 1
                    t += (f'<span class="m" style="left:{px + (0 if sx > 0 else -2.5)}mm;top:{py}mm;width:2.5mm;height:0"></span>'
                          f'<span class="m" style="left:{px}mm;top:{py + (0 if sy > 0 else -2.5)}mm;width:0;height:2.5mm"></span>')
    return f'<section class="pg">{t}</section>'


doc = f"""<!doctype html><html lang="es"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;1,500&display=swap" rel="stylesheet">
<style>@page{{size:letter;margin:0}}
*{{margin:0;padding:0;box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.pg{{position:relative;width:{PW}mm;height:{PH}mm;page-break-after:always;overflow:hidden}}
.t{{position:absolute;width:{L}mm;height:{L}mm;display:flex;flex-direction:column;align-items:center;justify-content:center;
font-family:'Cormorant Garamond',Georgia,serif;border:.35mm solid #e8b838}}
.t.crema{{background:radial-gradient(circle at 85% 8%,#f6e6b4,#fbf7ef 60%);color:#1f2a5a}}
.t.azul{{background:radial-gradient(circle at 85% 8%,#2d3a78,#1f2a5a 70%);color:#fff}}
.t img{{width:{L * 0.62}mm;height:{L * 0.62}mm}}
.t b{{font-size:{L * 0.2}mm;line-height:1;font-weight:600;margin-top:{L * 0.03}mm}}
.t i{{font-size:{L * 0.085}mm;letter-spacing:.12em;text-transform:uppercase;font-style:normal;opacity:.75;margin-top:{L * 0.02}mm;font-family:Jost,sans-serif}}
.t.azul b{{color:#e8b838}}
.m{{position:absolute;border-top:.2mm solid #777;border-left:.2mm solid #777}}</style></head>
<body>{pagina('crema')}{pagina('azul')}</body></html>"""
out = ROOT / "etiquetas"
out.mkdir(exist_ok=True)
(out / "etiquetas-cajas.html").write_text(doc, encoding="utf-8")
subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=15000",
                f"--print-to-pdf={out / 'etiquetas-cajas.pdf'}", (out / "etiquetas-cajas.html").as_uri()],
               check=True, capture_output=True)
print(f"{cols}x{rows} = {cols * rows} carátulas de {L} mm por página -> {out / 'etiquetas-cajas.pdf'}")
