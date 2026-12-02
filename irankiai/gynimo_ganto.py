#!/usr/bin/env python3
"""Ganto diagramos dalys gynimo skaidrei „90 savaičių, šeši etapai“ (10 min. versija).

Iš `artefaktai/15-ganto-diagrama.png` (eksportuota per „Excel“, žr. HANDOFF) iškerpamos
dvi dalys, kad tekstas skaidrėje būtų didesnis:
- `gynimas/diagramos/ganto-1.png` – 1 ir 2 etapai su visais darbais; laiko juosta – tik
  jų savaitės (iki 2026-12-07 gairės);
- `gynimas/diagramos/ganto-2.png` – 3–6 etapų antraštės be darbų; laiko juosta prasideda
  2026-12-07 (3 etapo pradžia), ne diagramos viduryje.

Koordinatės – dabartinio PNG pikseliai; jei Ganto diagrama pasikeis ir bus eksportuota iš
naujo, patikra žemiau sustabdys skriptą – tada koordinates reikia atnaujinti.

Naudojimas (šakniniame aplanke): uv run --with pillow python3 irankiai/gynimo_ganto.py
(arba `make gynimo-diagramos`).
"""
import pathlib
import sys

from PIL import Image

SAKNIS = pathlib.Path(__file__).resolve().parent.parent
SALTINIS = SAKNIS / 'artefaktai/15-ganto-diagrama.png'
ISVESTIS = SAKNIS / 'gynimas/diagramos'

KAIRE = 41            # lentelės rėmo kairė linija
LENTELE_IKI = 862     # lentelės dalis (Veikla … Pabaiga) su storu rėmu
SAVAITE_0 = 860       # 2026-09-28 savaitės kairys kraštas
SAVAITE = 24.35       # savaitės plotis
ANTRASTE = (67, 126)  # metai, mėnesiai, savaitės ir rėmo linija
ETAPAI = {3: (681, 721), 4: (1038, 1078), 5: (1435, 1475), 6: (1713, 1752)}
IKI_3_ETAPO = 680     # 1–2 etapai baigiasi ties 3 etapo eilute
APACIA = (1989, 1991)  # apatinė rėmo linija
METAI_2026 = (864, 70, 900, 85)  # užrašas „2026“ metų eilutėje
DESINE = 2127


def savaites_x(n):
    return round(SAVAITE_0 + n * SAVAITE)


def violetine(img, y0, y1):
    r, g, b = img.getpixel((400, (y0 + y1) // 2))[:3]
    return r > 150 and g < 100 and b > 170


def main():
    img = Image.open(SALTINIS).convert('RGB')
    if img.size != (2165, 2124) or not all(violetine(img, *v) for v in ETAPAI.values()):
        sys.exit('KLAIDA: 15-ganto-diagrama.png pasikeitė – atnaujinkite koordinates irankiai/gynimo_ganto.py')
    # virš lentelės antraštės – geltono langelio „Projekto pradžia“ apatinė linija: nuvalyti
    for y in range(ANTRASTE[0], ANTRASTE[0] + 2):
        for x in range(KAIRE, LENTELE_IKI - 2):
            img.putpixel((x, y), (255, 255, 255))

    # 1 dalis: 1–2 etapai, savaitės 0–10 (10-oji – 2026-12-07 gairė)
    x1 = savaites_x(11) + 1
    dalis1 = img.crop((KAIRE, ANTRASTE[0], x1, IKI_3_ETAPO))
    # dešinysis rėmas
    for y in range(dalis1.height):
        for dx in (1, 2):
            dalis1.putpixel((dalis1.width - dx, y), (0, 0, 0))
    for x in range(dalis1.width):
        for dy in (1, 2):
            dalis1.putpixel((x, dalis1.height - dy), (0, 0, 0))
    dalis1.save(ISVESTIS / 'ganto-1.png', optimize=True)

    # 2 dalis: 3–6 etapų antraštės, savaitės nuo 10 (2026-12-07)
    xs = savaites_x(10)
    juostos = [ANTRASTE] + [ETAPAI[k] for k in (3, 4, 5, 6)] + [APACIA]
    plotis = (LENTELE_IKI - KAIRE) + (DESINE - xs)
    aukstis = sum(y1 - y0 for y0, y1 in juostos)
    dalis2 = Image.new('RGB', (plotis, aukstis), 'white')
    y = 0
    for y0, y1 in juostos:
        dalis2.paste(img.crop((KAIRE, y0, LENTELE_IKI, y1)), (0, y))
        dalis2.paste(img.crop((xs, y0, DESINE, y1)), (LENTELE_IKI - KAIRE, y))
        y += y1 - y0
    # metų eilutėje laiko juosta prasideda 2026 m., o užrašas „2026“ liko iškirptoje dalyje
    dalis2.paste(img.crop(METAI_2026), (LENTELE_IKI - KAIRE + 4, METAI_2026[1] - ANTRASTE[0]))
    dalis2.save(ISVESTIS / 'ganto-2.png', optimize=True)
    print(f'Gerai: ganto-1.png {dalis1.size}, ganto-2.png {dalis2.size}')


if __name__ == '__main__':
    main()
