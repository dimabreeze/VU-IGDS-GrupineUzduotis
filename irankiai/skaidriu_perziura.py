#!/usr/bin/env python3
"""Gynimo skaidrių peržiūra naršyklėje be „Slides“ puslapio.

Sujungia vienos skaidrių versijos failus (`gynimas/skaidres-N/project/`) į vieną
HTML puslapį: kiekviena skaidrė – 1920 × 1080, paveikslai (`/_blob/<id>`) pakeičiami
saugyklos failais pagal `gynimas/vaizdai.json`, paspaudimu rodomi elementai
(`fragment`) rodomi iš karto, kalbėtojo pastabos paslepiamos.

Naudojimas (šakniniame aplanke):
    python3 irankiai/skaidriu_perziura.py gynimas/skaidres-2 perziura.html [skaidrė,skaidrė,…]

Ekrano nuotrauka per Google Chrome (aukštis = 1120 × skaidrių skaičius):
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new \\
        --hide-scrollbars --allow-file-access-from-files --virtual-time-budget=12000 \\
        --window-size=1920,1120 --screenshot=perziura.png "file://$PWD/perziura.html"
"""
import json
import pathlib
import re
import sys

SAKNIS = pathlib.Path(__file__).resolve().parent.parent
# paveikslas, kurio failo nėra, pakeičiamas permatomu 1 × 1 GIF
TUSCIAS = 'data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7'

PAGRINDAS = """* { margin: 0 } body { font: 32px/1.2 sans-serif; background: #777 }
body > section { width: 1920px !important; height: 1080px !important; overflow: hidden !important;
  box-sizing: border-box !important; position: relative; isolation: isolate; margin-bottom: 40px }
section[hidden], aside { display: none !important }
h1 { font-size: 96px; font-weight: 600 } h2 { font-size: 64px; font-weight: 600 } h3 { font-size: 44px; font-weight: 600 }
p, li, h1, h2, h3, td, th { overflow-wrap: break-word; text-wrap: pretty }
table { width: 100%; border-collapse: separate; border-spacing: 0; border: solid #0003; border-width: 2px 0 0 2px }
th, td { padding: .35em .6em; text-align: left; border: solid #0003; border-width: 0 2px 2px 0 }
x-shape, x-icon, x-embed { display: block }
"""


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    versija = pathlib.Path(sys.argv[1]) / 'project'
    isvestis = pathlib.Path(sys.argv[2])
    tik = sys.argv[3].split(',') if len(sys.argv) > 3 else None
    vaizdai = json.loads((SAKNIS / 'gynimas/vaizdai.json').read_text())
    rinkinys = json.loads((versija / 'deck.json').read_text())
    stilius = (versija / 'deck.css').read_text()
    sriftai = sorted({f['href'] for f in rinkinys['faces'].values() if 'href' in f})

    def paveikslas(m):
        blob = m.group(1)
        if blob not in vaizdai:
            sys.exit(f'KLAIDA: paveikslo {blob} nėra gynimas/vaizdai.json')
        failas = SAKNIS / vaizdai[blob]
        if not failas.exists():
            # svetimi paveikslai (gynimas/vaizdai/svetimi/) ištrinti – jų vietoje tuščia
            return TUSCIAS
        return 'file://' + str(failas)

    skaidres = []
    for sid in tik or rinkinys['order']:
        h = (versija / f'slides/{sid}.html').read_text()
        h = re.sub(r'/_blob/([0-9a-f]{32})', paveikslas, h)
        h = re.sub(r'class="([^"]*\bfragment\b[^"]*)"', r'class="\1 visible"', h)
        skaidres.append(h)
    nuorodos = ''.join(f'<link rel="stylesheet" href="{s}">' for s in sriftai)
    isvestis.write_text(f'<!doctype html><meta charset="utf-8">{nuorodos}<style>{PAGRINDAS}\n{stilius}</style>\n'
                        + '\n'.join(skaidres) + '\n')
    print(f'Gerai: {isvestis}, skaidrių: {len(skaidres)}')


if __name__ == '__main__':
    main()
