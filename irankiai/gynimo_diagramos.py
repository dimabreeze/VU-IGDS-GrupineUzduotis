#!/usr/bin/env python3
"""Gynimo skaidrių diagramų kopijos (3 skaidrių versija, `gynimas/skaidres-3/`).

Iš `artefaktai/09-dsd.drawio` ir `artefaktai/08-loginis-er.drawio` sukuria kopijas
`gynimas/diagramos/*.drawio`, kuriose palikti tik nurodyti elementai, ir eksportuoja
jas į PNG. Originalai nekeičiami (į juos nurodo ataskaita).

Taisyklės:
- paliekami tik nurodyti elementai ir tik tie srautai (ryšiai), kurių abu galai paliekami;
- visos to paties paveikslo versijos turi vienodą drobę (nematomas stačiakampis per
  visos diagramos ribas), todėl skaidrėje vieną versiją galima uždėti ant kitos;
- nauji elementai paryškinami (žalsva linija), seni gali būti pritemdyti; seni elementai, į kuriuos
  veda paryškinti srautai, nepritemdomi;
- duomenų srautų diagramos kopijose legenda pašalinta, blokų šriftas padidintas.

Naudojimas (šakniniame aplanke): python3 irankiai/gynimo_diagramos.py  (arba make gynimo-diagramos)
"""
import pathlib
import re
import subprocess
import xml.etree.ElementTree as ET

SAKNIS = pathlib.Path(__file__).resolve().parent.parent
ISVESTIS = SAKNIS / 'gynimas/diagramos'

ZALIA = '#0F766E'
RAUDONA = '#B91C1C'

# ---------------------------------------------------------------- duomenų srautų diagrama

# blokų šriftas skaidrėse (originale 20); ilgesniems pavadinimams – mažesnis, kad tilptų
DSD_SRIFTAS = {'E3': '21', 'P6': '21', 'P7': '21'}

DSD_3 = {'E1', 'E2', 'P1', 'P2', 'P3', 'DS1', 'DS2', 'DS3', 'DS4', 'DS5'}
DSD_4A = DSD_3 | {'E3', 'P6', 'DS7'}
DSD_4 = DSD_4A | {'P7'}
DSD_5 = DSD_4 | {'P4', 'DS6'}
DSD_7 = DSD_5 | {'P5', 'DS8'}
# Srautas P3 -> DS4 („Pažymėjimo duomenys“) atsirado 2026-11-28 (pažymėjimas tikrinamas ir
# išduodant), todėl iki 6 bloko jis nerodomas.
VELESNI_SRAUTAI = {'fN'}
# Užimtumo tikrinimas: P2, P4, P6 -> P1 ir DS5, DS6, DS7 -> P1
P1_SRAUTAI = {'f16', 'f23', 'f39', 'f28', 'f30', 'f29'}

DSD_VERSIJOS = {
    # pavadinimas: (elementai, ar rodyti vėlesnius srautus, paryškinti elementai, paryškinti srautai, pritemdyti kitus)
    'dsd-3': (DSD_3, False, set(), set(), False),
    'dsd-4a': (DSD_4A, False, {'E3', 'P6', 'DS7'}, None, True),
    'dsd-4': (DSD_4, False, {'E3', 'P6', 'DS7', 'P7'}, None, True),
    'dsd-4-0': (DSD_4, False, set(), set(), False),
    'dsd-5': (DSD_5, False, {'P4', 'DS6'}, None, True),
    'dsd-5p': (DSD_5, False, {'P1', 'P2', 'P4', 'P6', 'DS5', 'DS6', 'DS7'}, P1_SRAUTAI, True),
    'dsd-6': (DSD_5, True, {'P3', 'DS4'}, {'fN'}, True),
    'dsd-6-0': (DSD_5, True, set(), set(), False),
    'dsd-7': (DSD_7, True, {'P5', 'DS8'}, None, True),
    'dsd-visa': (DSD_7, True, set(), set(), False),
    'dsd-trys': (DSD_7, True, {'P4', 'DS6', 'P5', 'DS8'}, None, True),
}

# ---------------------------------------------------------------- loginė ER diagrama

ER_4B = {'NUOMA', 'FIL', 'MOTO', 'PERK', 'r_isdf', 'r_grzf', 'r_nuom', 'r_is', 'r_i', 'r_perk', 'a159', 'a161'}
ER_4A = ER_4B - {'PERK', 'r_is', 'r_i', 'r_perk', 'a159', 'a161'}
ER_6 = {'KL', 'r_teise', 'a51', 'KAT', 'r_reik', 'MOD'}
ER_7 = {'TAR', 'r_ikain', 'NUOMA', 'r_apima', 'BAUD', 'a91', 'a95', 'a87', 'a89'}
ER_9 = {'KL', 'r_nau1', 'PASK', 'a97', 'a99', 'a101'}

ER_VERSIJOS = {
    # pavadinimas: (elementai, paryškinti, drobė pagal kurią versiją)
    'er-4a': (ER_4A, {'r_isdf', 'r_grzf'}, ER_4B),
    'er-4b': (ER_4B, {'PERK', 'r_is', 'r_i', 'r_perk', 'a159', 'a161'}, ER_4B),
    'er-6': (ER_6, {'r_teise', 'a51'}, ER_6),
    'er-7': (ER_7, {'r_ikain'}, ER_7),
    'er-9': (ER_9, set(), ER_9),
}


def stilius(s, **keisti):
    """Pakeičia arba prideda draw.io stiliaus raktus (raktai be reikšmės, pvz. `rhombus`, lieka)."""
    raktai = {}
    for d in (s or '').split(';'):
        if d:
            k, lygu, v = d.partition('=')
            raktai[k] = v if lygu else None
    raktai.update(keisti)
    return ''.join(f'{k};' if v is None else f'{k}={v};' for k, v in raktai.items())


def ribos(langeliai):
    """Elementų ir srautų lūžio taškų ribos (x0, y0, x1, y1)."""
    xs, ys = [], []
    for c in langeliai:
        g = c.find('mxGeometry')
        if g is None:
            continue
        if c.get('vertex') == '1':
            x, y = float(g.get('x', 0)), float(g.get('y', 0))
            xs += [x, x + float(g.get('width', 0))]
            ys += [y, y + float(g.get('height', 0))]
        else:
            for p in g.iter('mxPoint'):
                if p.get('as') in ('offset',):
                    continue
                if p.get('x') is not None and p.get('y') is not None:
                    xs.append(float(p.get('x')))
                    ys.append(float(p.get('y')))
    return min(xs), min(ys), max(xs), max(ys)


def nematomas(langelio_id, r, tarpas=40):
    x0, y0, x1, y1 = r
    c = ET.Element('mxCell', id=langelio_id, value='', vertex='1', parent='1',
                   style='rounded=0;whiteSpace=wrap;html=1;fillColor=none;strokeColor=none;')
    ET.SubElement(c, 'mxGeometry', x=str(x0 - tarpas), y=str(y0 - tarpas),
                  width=str(x1 - x0 + 2 * tarpas), height=str(y1 - y0 + 2 * tarpas), **{'as': 'geometry'})
    return c


def saltinis(c):
    # f6 („Rezervacija kliento vardu“) nubrėžtas nuo taško, jo pradžia – E2
    return c.get('source') or ('E2' if c.get('id') == 'f6' else None)


def kopija(saltinio_failas, pavadinimas, palikti, paryskinti_el, paryskinti_sr, pritemdyti,
           drobes_elementai, srautu_filtras=None, dsd=False, papildomi=()):
    medis = ET.parse(SAKNIS / saltinio_failas)
    saknis = medis.getroot().find('.//root')
    visi = list(saknis)

    def ar_srautas(c):
        return c.get('edge') == '1'

    def lieka(c, aibe, filtras=None):
        cid = c.get('id')
        if cid in ('0', '1'):
            return True
        if ar_srautas(c):
            if filtras and not filtras(c):
                return False
            return saltinis(c) in aibe and c.get('target') in aibe
        return cid in aibe

    # drobė – visų drobės elementų ir jų srautų ribos
    drobe = [c for c in visi if c.get('id') not in ('0', '1') and lieka(c, drobes_elementai)]
    r = ribos(drobe + [p for p in papildomi if p.get('vertex') == '1'])

    def paryskintas_srautas(c):
        if paryskinti_sr is None:
            return saltinis(c) in paryskinti_el or c.get('target') in paryskinti_el
        return c.get('id') in paryskinti_sr

    # seni elementai, į kuriuos veda paryškinti srautai, nepritemdomi (bet ir neparyškinami),
    # kad paryškinta rodyklė nesibaigtų pritemdytame elemente
    kaimynai = {g for c in visi if ar_srautas(c) and lieka(c, palikti, srautu_filtras) and paryskintas_srautas(c)
                for g in (saltinis(c), c.get('target'))} - set(paryskinti_el)

    for c in visi:
        if not lieka(c, palikti, srautu_filtras):
            saknis.remove(c)
            continue
        if c.get('id') in ('0', '1'):
            continue
        st = c.get('style', '')
        # DSD: įterptinės spalvos (pvz. juodas tekstas) trukdytų paryškinti ir pritemdyti
        if dsd:
            c.set('value', re.sub(r'<span style="[^"]*">', '<span>', c.get('value', '')))
        if dsd and c.get('vertex') == '1':
            st = stilius(st, fontSize=DSD_SRIFTAS.get(c.get('id'), '24'))
        elif not dsd:
            # ER iškarpos rodomos sumažintos, todėl šriftas didesnis (originale 17–19)
            dydis = '20' if 'ellipse' in st else '22' if ('rhombus' in st or c.get('edge') == '1') else '24'
            st = stilius(st, fontSize=dydis)
        if ar_srautas(c):
            if paryskintas_srautas(c):
                st = stilius(st, strokeColor=ZALIA, strokeWidth='4', fontColor=ZALIA, fontStyle='1')
            elif pritemdyti:
                st = stilius(st, opacity='30', textOpacity='35')
        else:
            if c.get('id') in paryskinti_el:
                st = stilius(st, strokeColor=ZALIA, strokeWidth='5')
            elif pritemdyti and c.get('id') not in kaimynai:
                st = stilius(st, opacity='30', textOpacity='35')
        c.set('style', st)
    for p in papildomi:
        saknis.append(p)
    saknis.append(nematomas('gynimo-drobe', r))
    failas = ISVESTIS / f'{pavadinimas}.drawio'
    medis.write(failas, encoding='utf-8', xml_declaration=False)
    return failas


def prisijungimo_bandymas():
    """9 blokas: 2026-11-18 pašalinta esybė ir jos ryšys, nupiešti perbraukti."""
    rys = ET.Element('mxCell', id='g_susijes', value='susijęs', vertex='1', parent='1',
                     style='rhombus;whiteSpace=wrap;html=1;fillColor=#FBE4E4;strokeColor=%s;dashed=1;'
                           'fontSize=22;fontColor=%s;fontStyle=8;' % (RAUDONA, RAUDONA))
    ET.SubElement(rys, 'mxGeometry', x='167.038', y='1300', width='196', height='66', **{'as': 'geometry'})
    es = ET.Element('mxCell', id='g_prisij', value='Prisijungimo bandymas', vertex='1', parent='1',
                    style='rounded=0;whiteSpace=wrap;html=1;fillColor=#FBE4E4;strokeColor=%s;dashed=1;'
                          'strokeWidth=2;fontSize=24;fontColor=%s;fontStyle=9;' % (RAUDONA, RAUDONA))
    ET.SubElement(es, 'mxGeometry', x='140.038', y='1420', width='250', height='52', **{'as': 'geometry'})
    s1 = ET.Element('mxCell', id='g_s1', value='', edge='1', parent='1', source='PASK', target='g_susijes',
                    style='endArrow=none;html=1;strokeColor=%s;dashed=1;' % RAUDONA)
    ET.SubElement(s1, 'mxGeometry', relative='1', **{'as': 'geometry'})
    s2 = ET.Element('mxCell', id='g_s2', value='', edge='1', parent='1', source='g_susijes', target='g_prisij',
                    style='endArrow=none;html=1;strokeColor=%s;dashed=1;' % RAUDONA)
    ET.SubElement(s2, 'mxGeometry', relative='1', **{'as': 'geometry'})
    return [rys, es, s1, s2]


def eksportuoti(failas, mastelis):
    png = failas.with_suffix('.png')
    subprocess.run(['drawio', '-x', '-f', 'png', '-s', str(mastelis), '-b', '20', '-o', str(png), str(failas)],
                   check=True, capture_output=True)
    return png


def main():
    ISVESTIS.mkdir(exist_ok=True)
    legenda = None
    medis = ET.parse(SAKNIS / 'artefaktai/09-dsd.drawio')
    legenda = {c.get('id') for c in medis.getroot().find('.//root')
               if c.get('id', '').startswith('leg') or c.get('id') in ('la', 'lb')
               or (c.get('edge') == '1' and not c.get('id', '').startswith('f'))}
    failai = []
    for vardas, (elem, velesni, el_hl, sr_hl, tams) in DSD_VERSIJOS.items():
        filtras = (lambda c: c.get('id') not in legenda) if velesni else \
            (lambda c: c.get('id') not in legenda and c.get('id') not in VELESNI_SRAUTAI)
        f = kopija('artefaktai/09-dsd.drawio', vardas, elem, el_hl, sr_hl, tams, DSD_7, filtras, dsd=True)
        failai.append((f, 2))
    for vardas, (elem, hl, drobe) in ER_VERSIJOS.items():
        papildomi = prisijungimo_bandymas() if vardas == 'er-9' else ()
        f = kopija('artefaktai/08-loginis-er.drawio', vardas, elem, hl, None, False, drobe, papildomi=papildomi)
        failai.append((f, 2))
    for f, m in failai:
        png = eksportuoti(f, m)
        print('Gerai:', png.relative_to(SAKNIS))


if __name__ == '__main__':
    main()
