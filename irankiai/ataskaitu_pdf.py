#!/usr/bin/env python3
"""Statistinių ataskaitų pavyzdžiai PDF ir PNG failais (ataskaitos 2 priedas).

Užklausos imamos iš db/ataskaitu_pavyzdziai.sql: kiekviena užklausa po eilute „-- pdf: <pavadinimas>“
tampa vienu PDF failu su viena lentele (artefaktai/12-ataskaitu-pavyzdziai/<pavadinimas>.pdf) ir jo PNG vaizdu,
kuris įterpiamas į ataskaitą. Pavadinimas – iš užklausos \\echo eilutės.

Duomenų bazė turi būti paruošta (schema, duomenys, funkcijos, ataskaitos); prisijungimas – PG* aplinkos
kintamieji. Paleidimas: make ataskaitu-pavyzdziai (laikina PostgreSQL 19 duomenų bazė be Docker).
Reikia: psql, Google Chrome (PDF spausdinimas), swiftc (PDF -> PNG).
"""
import csv
import html
import io
import os
import re
import subprocess
import sys
import tempfile

DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(DIR, '..')
SQL = os.path.join(ROOT, 'db', 'ataskaitu_pavyzdziai.sql')
OUT = os.path.join(ROOT, 'artefaktai', '12-ataskaitu-pavyzdziai')
CHROME = os.environ.get('CHROME', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
BUSENA = '2026-11-19 12:00'

CSS = """
@page { size: A4; margin: 16mm 16mm; }
body { font-family: Helvetica, Arial, sans-serif; font-size: 9pt; color: #111; }
.imone { font-size: 9pt; color: #555; margin: 0 0 2mm; }
h1 { font-size: 14pt; margin: 0 0 1mm; }
.paaiskinimas { font-size: 9pt; color: #555; margin: 0 0 5mm; }
table { border-collapse: collapse; }
th, td { border: 0.6pt solid #999; padding: 0.7mm 2.5mm; }
th { background: #e8eef7; text-align: left; font-weight: bold; }
td.sk { text-align: right; font-variant-numeric: tabular-nums; }
"""


def uzklausos():
    """(pavadinimas, antraštė, SQL) iš ataskaitu_pavyzdziai.sql."""
    tekstas = open(SQL, encoding='utf-8').read()
    for m in re.finditer(r"^-- pdf: (\S+)\n\\echo '== ([^']+)'\n(.*?;)\s*$", tekstas, re.M | re.S):
        yield m.group(1), m.group(2), m.group(3)


def vykdyti(sql):
    r = subprocess.run(['psql', '-X', '-q', '--csv', '-v', 'ON_ERROR_STOP=1',
                        '-c', "SET motonuoma.dabar = '%s'" % BUSENA, '-c', sql],
                       capture_output=True, text=True)
    if r.returncode:
        sys.exit('KLAIDA: ' + r.stderr)
    eilutes = list(csv.reader(io.StringIO(r.stdout)))
    return eilutes[0], eilutes[1:]


def skaicius(v):
    return re.fullmatch(r'-?\d+(\.\d+)?', v or '') is not None


def langelis(v):
    if skaicius(v):
        return '<td class="sk">%s</td>' % v.replace('.', ',')
    return '<td>%s</td>' % html.escape(v or '–')


def puslapis(antraste, funkcija, galva, eilutes):
    th = ''.join('<th>%s</th>' % html.escape(g) for g in galva)
    tr = ''.join('<tr>%s</tr>' % ''.join(langelis(v) for v in e) for e in eilutes)
    return ('<!doctype html><html lang="lt"><head><meta charset="utf-8"><style>%s</style></head><body>'
            '<p class="imone">UAB „Brrrūm“ · Motociklų nuomos IS · statistinė ataskaita</p>'
            '<h1>%s</h1>'
            '<p class="paaiskinimas">Pavyzdys iš bandomųjų duomenų (būsena %s). Funkcija <code>%s</code> '
            '(db/ataskaitos.sql).</p>'
            '<table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></body></html>'
            % (CSS, html.escape(antraste), BUSENA, funkcija, th, tr))


def main():
    os.makedirs(OUT, exist_ok=True)
    tmp = tempfile.mkdtemp(prefix='ataskaitu-pdf-')
    png_irankis = os.path.join(tmp, 'pdf_png')
    subprocess.run(['swiftc', '-O', '-o', png_irankis, os.path.join(DIR, 'pdf_png.swift')], check=True)
    kiek = 0
    for vardas, antraste, sql in uzklausos():
        funkcija = re.search(r'"(ataskaita\w+)"', sql).group(1)
        galva, eilutes = vykdyti(sql)
        htm = os.path.join(tmp, vardas + '.html')
        open(htm, 'w', encoding='utf-8').write(puslapis(antraste, funkcija, galva, eilutes))
        pdf = os.path.join(OUT, vardas + '.pdf')
        subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                        '--user-data-dir=' + os.path.join(tmp, 'profilis'),
                        '--print-to-pdf=' + pdf, 'file://' + htm],
                       check=True, capture_output=True)
        puslapiai = len(re.findall(rb'/Type\s*/Page\b', open(pdf, 'rb').read()))
        if puslapiai != 1:
            sys.exit('KLAIDA: %s.pdf – %d puslapiai, turi būti 1' % (vardas, puslapiai))
        subprocess.run([png_irankis, pdf, os.path.join(OUT, vardas + '.png'), '3'], check=True)
        print('%-28s %3d eil.  %s' % (vardas, len(eilutes), antraste))
        kiek += 1
    if kiek != 7:
        sys.exit('KLAIDA: tikėtasi 7 užklausų, rasta %d' % kiek)
    print('Sukurta: %s (%d PDF ir PNG)' % (os.path.relpath(OUT), kiek))


if __name__ == '__main__':
    main()
