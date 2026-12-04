#!/usr/bin/env python3
"""Gynimo skaidrių versija PowerPoint formatu su paspaudimų animacijomis.

„Slides“ eksportas į PPTX paspaudimu rodomų elementų (`fragment`) nepaverčia
„PowerPoint“ animacijomis, todėl ši priemonė kiekvieną skaidrę nupiešia kiekvienu
paspaudimo žingsniu (Google Chrome, 1920 × 1080) ir sudeda kadrus vieną ant kito:
kiekvienas kitas kadras atsiranda paspaudus („Fade“). Kalbėtojo pastabos (`<aside>`)
perkeliamos į PPTX pastabas. Tekstas skaidrėse – paveikslas, jo PPTX faile taisyti
negalima: taisoma HTML, tada failas surenkamas iš naujo.

Žingsnių tvarka – kaip „Slides“: pirma elementai su `data-fragment-index` (mažiausias
pirmas, vienodas indeksas – tas pats paspaudimas), tada be indekso – failo tvarka.
Paslėptos skaidrės (`hidden`) praleidžiamos.

Naudojimas (šakniniame aplanke; reikia `uv` ir interneto šriftams):
    uv run --with python-pptx python3 irankiai/skaidres_pptx.py gynimas/skaidres-4 gynimas/skaidres-4/skaidres-4.pptx
arba `make gynimo-pptx`.
"""
import concurrent.futures
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

from lxml import etree
from pptx import Presentation
from pptx.util import Emu

SAKNIS = pathlib.Path(__file__).resolve().parent.parent
# skaidrėje paveikslas, kurio failo nėra, pakeičiamas permatomu 1 × 1 GIF
TUSCIAS = 'data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7'
sys.path.insert(0, str(SAKNIS / 'irankiai'))
from skaidriu_perziura import PAGRINDAS  # noqa: E402

CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
FRAG = re.compile(r'<([a-z][\w-]*)\b([^>]*?)\bclass="([^"]*\bfragment\b[^"]*)"([^>]*)>')
P = 'http://schemas.openxmlformats.org/presentationml/2006/main'


def zingsniai(h):
    """Grąžina kiekvieno fragmento žingsnio numerį (1, 2, …) dokumento tvarka."""
    fr = []
    for m in FRAG.finditer(h):
        idx = re.search(r'data-fragment-index="(\d+)"', m.group(2) + m.group(4))
        fr.append(int(idx.group(1)) if idx else None)
    su = sorted({i for i in fr if i is not None})
    numeris = {i: n + 1 for n, i in enumerate(su)}
    kitas = len(su)
    rez = []
    for i in fr:
        if i is None:
            kitas += 1
            rez.append(kitas)
        else:
            rez.append(numeris[i])
    return rez


def kadras(h, zingsnis_nr, z):
    """Skaidrės HTML, kuriame matomi fragmentai iki z žingsnio."""
    it = iter(zingsnis_nr)

    def keisti(m):
        n = next(it)
        kl = m.group(3)
        if n <= z:
            kl += ' visible' + (' current-fragment' if n == z else '')
        return f'<{m.group(1)}{m.group(2)}class="{kl}"{m.group(4)}>'
    return FRAG.sub(keisti, h)


def piesti(html, png):
    subprocess.run([CHROME, '--headless=new', '--hide-scrollbars', '--allow-file-access-from-files',
                    f'--user-data-dir={png.with_suffix(".profilis")}', '--virtual-time-budget=8000',
                    '--window-size=1920,1080', f'--screenshot={png}', f'file://{html}'],
                   check=True, capture_output=True)
    jpg = png.with_suffix('.jpg')
    subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '85', str(png), '--out', str(jpg)],
                   check=True, capture_output=True)
    return jpg


def animacijos(skaidre, ids):
    """Kiekvienam paveikslui iš `ids` – atsiradimas paspaudus („Fade“, 0,4 s)."""
    if not ids:
        return
    n = [2]

    def cid():
        n[0] += 1
        return n[0]
    pasp = []
    for sp in ids:
        a, b, c, d, e = cid(), cid(), cid(), cid(), cid()
        pasp.append(
            f'<p:par><p:cTn id="{a}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:childTnLst>'
            f'<p:par><p:cTn id="{b}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
            f'<p:par><p:cTn id="{c}" presetID="10" presetClass="entr" presetSubtype="0" fill="hold" grpId="0" nodeType="clickEffect">'
            f'<p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
            f'<p:set><p:cBhvr><p:cTn id="{d}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>'
            f'<p:tgtEl><p:spTgt spid="{sp}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst>'
            f'</p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set>'
            f'<p:animEffect transition="in" filter="fade"><p:cBhvr><p:cTn id="{e}" dur="400"/>'
            f'<p:tgtEl><p:spTgt spid="{sp}"/></p:tgtEl></p:cBhvr></p:animEffect>'
            f'</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>')
    bld = ''.join(f'<p:bldP spid="{sp}" grpId="0"/>' for sp in ids)
    xml = (f'<p:timing xmlns:p="{P}"><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>'
           f'<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>'
           + ''.join(pasp) +
           '</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
           '<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>'
           f'</p:childTnLst></p:cTn></p:par></p:tnLst><p:bldLst>{bld}</p:bldLst></p:timing>')
    skaidre._element.append(etree.fromstring(xml))


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    versija = SAKNIS / sys.argv[1] / 'project'
    isvestis = SAKNIS / sys.argv[2]
    vaizdai = json.loads((SAKNIS / 'gynimas/vaizdai.json').read_text())
    rinkinys = json.loads((versija / 'deck.json').read_text())
    stilius = (versija / 'deck.css').read_text()
    sriftai = ''.join(f'<link rel="stylesheet" href="{f["href"]}">'
                      for f in {f['href']: f for f in rinkinys['faces'].values() if 'href' in f}.values())

    nera = set()

    def paveikslas(m):
        if m.group(1) not in vaizdai:
            sys.exit(f'KLAIDA: paveikslo {m.group(1)} nėra gynimas/vaizdai.json')
        failas = SAKNIS / vaizdai[m.group(1)]
        if not failas.exists():
            # svetimi paveikslai (gynimas/vaizdai/svetimi/) ištrinti – jų vietoje tuščia
            if failas not in nera:
                nera.add(failas)
                print(f'Įspėjimas: nėra failo {failas.relative_to(SAKNIS)} – vietoje paveikslo tuščia', file=sys.stderr)
            return TUSCIAS
        return 'file://' + str(failas)

    darbai, skaidres = [], []
    laik = pathlib.Path(tempfile.mkdtemp(prefix='skaidres_pptx_'))
    for nr, sid in enumerate(rinkinys['order']):
        h = (versija / f'slides/{sid}.html').read_text()
        if re.match(r'<section\b[^>]*\shidden\b', h):
            continue
        h = re.sub(r'/_blob/([0-9a-f]{32})', paveikslas, h)
        pastabos = re.search(r'<aside>(.*?)</aside>', h, re.S)
        zn = zingsniai(h)
        kadrai = []
        for z in range(0, max(zn, default=0) + 1):
            html = laik / f'{sid}-{z}.html'
            html.write_text(f'<!doctype html><meta charset="utf-8">{sriftai}<style>{PAGRINDAS}\n'
                            f'body {{ background: none }} body > section {{ margin-bottom: 0 }}\n{stilius}\n'
                            # puslapio numeris (CSS skaitiklis) – skaidrės vieta rinkinyje, nors kadre ji viena
                            f'body {{ counter-reset: page {nr} }}</style>\n'
                            + kadras(h, zn, z))
            kadrai.append(len(darbai))
            darbai.append((html, laik / f'{sid}-{z}.png'))
        skaidres.append((sid, kadrai, pastabos.group(1).strip() if pastabos else ''))

    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        jpg = list(ex.map(lambda d: piesti(*d), darbai))

    prs = Presentation()
    prs.slide_width, prs.slide_height = Emu(12192000), Emu(6858000)
    tuscia = prs.slide_layouts[6]
    for sid, kadrai, pastabos in skaidres:
        s = prs.slides.add_slide(tuscia)
        ids = []
        for n, k in enumerate(kadrai):
            pic = s.shapes.add_picture(str(jpg[k]), 0, 0, prs.slide_width, prs.slide_height)
            pic.name = f'{sid} {n}'
            if n:
                ids.append(pic.shape_id)
        animacijos(s, ids)
        if pastabos:
            s.notes_slide.notes_text_frame.text = pastabos
    isvestis.parent.mkdir(parents=True, exist_ok=True)
    prs.save(isvestis)
    shutil.rmtree(laik)
    print(f'Gerai: {isvestis.relative_to(SAKNIS)} – skaidrių {len(skaidres)}, kadrų {len(darbai)}, '
          f'{isvestis.stat().st_size / 1e6:.1f} MB')


if __name__ == '__main__':
    main()
