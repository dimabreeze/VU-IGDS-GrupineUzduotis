# Motociklų nuomos informacinė sistema

VU MIF, Informacinių sistemų inžinerija, I kursas.
Dalykas „Informacinės ir grupinio darbo sistemos“ (lekt. Gediminas Navickas), grupinė užduotis.

Studentai: Dmitrij Kosmakov, Antanas Čypas.

Darbo planas: [`projektas/planas.md`](projektas/planas.md). Priimti sprendimai: [`projektas/sprendimai.md`](projektas/sprendimai.md).

| Aplankas | Turinys |
|---|---|
| `artefaktai/` | Darbo turinys pagal plano žingsnius: tekstinės dalys, prie jų – diagramų šaltiniai (`.drawio`, Ganto diagramos – `.xlsx`) ir paveikslai (`.png`) tuo pačiu numeriu. `03-analogai-uzrasai.md` – pradinė rinkos apžvalga; `12-ataskaitu-pavyzdziai/` – statistinių ataskaitų pavyzdžiai (PDF ir PNG, ataskaitos 2 priedas); `13-dizainas/` – sąsajos maketai (HTML, CSS ir jų paveikslai) ir konkurentų svetainių ekrano nuotraukos (`ekrano-nuotraukos/`) |
| `db/` | Bandomoji duomenų bazė savikontrolei (žr. žemiau) |
| `irankiai/` | Ataskaitos surinkimo, paveikslų ir pavyzdžių generavimo įrankiai (paleidžiami per `Makefile`) |
| `ataskaita/` | Galutinė ataskaita (`Brrrum_IS_ataskaita.docx` ir `.pdf`), jos tekstas `ataskaita.md` ir šablono kopija |
| `gynimas/` | Gynimo medžiaga: trys skaidrių versijos (šaltiniai; pagrindinė – 3, „Techninio projekto suderinimas“), diagramų kopijos skaidrėms, kalbos scenarijus, tikėtini klausimai (žr. `gynimas/README.md`); į ataskaitą neįeina |
| `projektas/` | Darbo planas (`planas.md`), sprendimų žurnalas (`sprendimai.md`) ir perdavimo užrašai Claude Code sesijoms (`HANDOFF.md`) |
| `saltiniai/` | Ataskaitos šablonas, laboratorinio darbo ER diagrama, dėstytojo anksčiau priimtos panaudos atvejų (PAD) ir duomenų srautų (DSD) diagramos bei Ganto diagrama (`lab-GANTT-diagrama.xlsx`), paskaitų skaidrės |
| `.claude/agents/` | Claude Code pagalbinių agentų aprašai: `auditorius` (nuoseklumo patikra), `tikrintojas` (patikros ir surinkimas), `vykdytojas` (priimtų pakeitimų perkėlimas į visas kopijas), `recenzentas` (vertinimas dėstytojo akimis), `gynimo-ruosejas` (klausimai gynimui), `redaktorius` (lietuvių kalba) |

Dažniausi veiksmai (duomenų bazės paleidimas, patikros, diagramų eksportas) surinkti `Makefile`; sąrašas – komanda `make` šakniniame aplanke (žr. „Greitas paleidimas su make“ žemiau).

## Ataskaitos surinkimas

Ataskaita surenkama iš `ataskaita/ataskaita.md` į šablono kopiją `ataskaita/sablono-kopija.docx`; šablonas `saltiniai/` nekeičiamas. Viskas atliekama komanda `make ataskaita` arba dviem komandomis šakniniame aplanke:

```bash
python3 irankiai/surinkti.py
```

```bash
sh irankiai/word.sh
```

Pirmoji sukuria `ataskaita/Brrrum_IS_ataskaita.docx`, antroji Microsoft Word programoje atnaujina laukus ir turinį ir išsaugo `ataskaita/Brrrum_IS_ataskaita.pdf` (jei ataskaita jau atidaryta Word programoje, ji uždaroma neišsaugojus). Reikia macOS, Microsoft Word ir Swift (šaltinio failų piktogramoms). Tekstas taisomas tik `ataskaita.md`: rankiniai `.docx` pakeitimai perrenkant dingsta. `ataskaita.md` sintaksė (reikalavimų ir testavimo atvejų blokai, paveikslų ir lentelių pavadinimai, nuorodos) aprašyta `surinkti.py` pradžioje. Po paveikslais pateikiamos nuorodos į jų šaltinio failus šioje GitHub saugykloje (`main` šaka), todėl tie failai turi būti išsiųsti į GitHub ir negali būti pervadinti.

## Bandomoji duomenų bazė

Savikontrolei sukurta PostgreSQL duomenų bazė su išgalvotais duomenimis (ataskaitoje nepateikiama). Failai aplanke `db/`:

| Failas | Paskirtis |
|---|---|
| `schema.sql` | Lentelės ir apribojimai pagal fizinę ER diagramą (`artefaktai/10-lenteles.md`) |
| `duomenys.sql` | Bandomieji duomenys: 3 filialai, 15 modelių, 40 motociklų, 40 klientų, 2025–2026 m. sezonų nuomos, 2027 m. rezervacijos, techninė priežiūra, perkėlimai, pavėluoto grąžinimo ir laukusio kliento atvejis. Būsena – 2026-11-19 12:00 |
| `generuoti_duomenis.py` | Skriptas, kuris sugeneruoja `duomenys.sql` (`python3 db/generuoti_duomenis.py`); duomenis keisti per jį, o ne rankomis |
| `patikra.sql` | Taisyklių, kurių neužtikrina duomenų bazės apribojimai, patikra (16 patikrų); visose eilutėse turi būti 0 pažeidimų |
| `funkcijos.sql` | 2.2.1 skyriaus funkcijos `tikrintiUzimtuma`, `tikrintiKlientoTeise`, `skaiciuotiKaina` ir operacijos pavyzdys `rezervuoti` (PL/pgSQL, `artefaktai/12-funkcijos.md`) |
| `funkciju_testai.sql` | Funkcijų pavyzdžiai su tikėtinu ir gautu rezultatu; stulpelyje „Sutampa“ visur turi būti `t` |
| `ataskaitos.sql` | Statistinių ataskaitų vadovui funkcijos (PA21): pajamos, rezervacijų kanalai, pavėluoti grąžinimai, grąžinimai į kitą filialą ir filialų balansas, motociklų naudojimas; parametrai – laikotarpis ir filialas |
| `ataskaitu_testai.sql` | Ataskaitų patikra (12 atvejų): konkretūs 3 testavimo atvejo duomenys ir sumos, palygintos su lentelėmis; stulpelyje „Sutampa“ visur turi būti `t` |
| `ataskaitu_pavyzdziai.sql` | Ataskaitų pavyzdžiai 2026 m. sezonui (`make local-ataskaitos` arba `make db-ataskaitos`). Iš užklausų, pažymėtų „-- pdf: <pavadinimas>“, `irankiai/ataskaitu_pdf.py` sukuria po vieną PDF su viena lentele ir jo PNG vaizdą `artefaktai/12-ataskaitu-pavyzdziai/` (`make ataskaitu-pavyzdziai`; reikia Google Chrome ir `swiftc`) |
| `lygiagreti_rezervacija.sh` | Dviejų vienu metu pateiktų rezervacijų pavyzdys (NFR 1.3.3.3): su užraktu įrašoma tik viena |
| `docker-compose.yml` | Duomenų bazės paleidimas Docker konteineryje |

**Greitas paleidimas su make** (iš šakninio aplanko):

| Komanda | Ką daro |
|---|---|
| `make db-tikrinti` | Paleidžia Docker duomenų bazę ir atlieka visas patikras: taisyklių patikrą, funkcijų pavyzdžius, ataskaitų patikrą ir lygiagrečias rezervacijas |
| `make db-up` / `make db-down` | Paleidžia (ir palaukia, kol įkelti duomenys) / sustabdo Docker duomenų bazę |
| `make db-reset` | Sukuria Docker duomenų bazę iš naujo (pakeitus `schema.sql`, `duomenys.sql`, `funkcijos.sql` ar `ataskaitos.sql`) |
| `make db-patikra`, `make db-testai`, `make db-ataskaitu-testai`, `make db-lygiagreti` | Atskiros patikros Docker duomenų bazėje |
| `make db-ataskaitos`, `make local-ataskaitos` | Statistinių ataskaitų pavyzdžiai (Docker / laikinoje duomenų bazėje be Docker) |
| `make ataskaitu-pavyzdziai` | Iš naujo sukuria ataskaitų pavyzdžių PDF ir PNG failus (`artefaktai/12-ataskaitu-pavyzdziai/`, ataskaitos 2 priedas) |
| `make db-psql` | Interaktyvus `psql` Docker duomenų bazėje |
| `make local-tikrinti` | Visos patikros be Docker: laikina PostgreSQL 19 duomenų bazė sukuriama ir po patikrų ištrinama |
| `make duomenys` | Iš naujo sugeneruoja `duomenys.sql` |
| `make iliustracijos` | Iš naujo sugeneruoja funkcijų taisyklių iliustracijas (`artefaktai/08-buvimo-vietos-taisykle.drawio`, `12-sutapimas`, `12-lygiagreti-rezervacija`, `12-pavelavimas`) skriptu `irankiai/iliustracijos.py` |
| `make diagramos` | Eksportuoja visas `.drawio` diagramas į PNG (ER diagramos – mastelis 1.5, iliustracijos – 3, kitos – 2) |
| `make gynimo-pptx` | Surenka 10 minučių gynimo skaidres PowerPoint formatu `gynimas/skaidres-4/skaidres-4.pptx`: kiekviena skaidrė – kadrai kiekvienam paspaudimui, kitas kadras atsiranda paspaudus, kalbėtojo pastabos perkeliamos (tekstas – paveikslas; svetimų paveikslų vietoje tuščia) |
| `make gynimo-diagramos` | Sukuria gynimo skaidrių diagramų kopijas `gynimas/diagramos/` (iš `09-dsd` ir `08-loginis-er`, originalai nekeičiami) ir eksportuoja jas į PNG |
| `make dizainas` | Eksportuoja sąsajos maketus (`artefaktai/13-dizainas/*.html`) į PNG per Google Chrome (reikia Node.js ≥ 22 ir interneto šriftui Inter) |
| `make ataskaita` | Surenka ataskaitą: `.docx` ir PDF per Microsoft Word (žr. „Ataskaitos surinkimas“) |

Patikros baigiasi eilute „Gerai: …“, o radus pažeidimą – „KLAIDA: …“ ir klaidos kodu. `db-lygiagreti` ir `local-tikrinti` reikia PostgreSQL 19 iš Homebrew (`brew install postgresql@19`), `diagramos` – draw.io.

**Su Docker** (reikia Docker Desktop arba OrbStack):

```bash
cd db
docker compose up -d
docker compose exec db psql -U motonuoma -d motonuoma -f /patikra.sql
docker compose exec db psql -U motonuoma -d motonuoma -f /funkciju_testai.sql
docker compose exec db psql -U motonuoma -d motonuoma -f /ataskaitu_testai.sql
```

Lygiagrečių rezervacijų pavyzdžiui reikia kompiuteryje įdiegto `psql`:

```bash
PGHOST=localhost PGPORT=5433 PGUSER=motonuoma PGPASSWORD=motonuoma PGDATABASE=motonuoma sh lygiagreti_rezervacija.sh
```

Prisijungimas (pvz., DBeaver): `localhost:5433`, duomenų bazė `motonuoma`, vartotojas ir slaptažodis `motonuoma`. Pakeitus `schema.sql`, `duomenys.sql` ar `funkcijos.sql`, duomenų bazę sukurti iš naujo: `docker compose down -v && docker compose up -d`. Sustabdyti neprarandant duomenų: `docker compose down`.

**SQL užklausos Docker duomenų bazėje.** Komandos vykdomos aplanke `db/`, kai konteineris paleistas. Lentelių ir atributų vardai rašomi dvigubose kabutėse (pvz., `"Motociklo modelis"`), todėl komandinėje eilutėje visą užklausą reikia apgaubti viengubomis kabutėmis.

Viena užklausa:

```bash
docker compose exec db psql -U motonuoma -d motonuoma -c 'SELECT "Miestas", "Telefonas" FROM "Filialas";'
```

Užklausos iš failo kompiuteryje (`-T` reikalingas, kai failas perduodamas per `<`):

```bash
docker compose exec -T db psql -U motonuoma -d motonuoma < uzklausa.sql
```

Interaktyvus darbas (`\dt` – lentelių sąrašas, `\d "Nuoma"` – lentelės struktūra, `\q` – išeiti):

```bash
docker compose exec db psql -U motonuoma -d motonuoma
```

Jei kompiuteryje įdiegtas `psql`, galima jungtis ir tiesiogiai:

```bash
PGPASSWORD=motonuoma psql -h localhost -p 5433 -U motonuoma -d motonuoma -c 'SELECT COUNT(*) FROM "Nuoma";'
```

**Be Docker** (įdiegtas PostgreSQL 19):

```bash
createdb motonuoma
psql -d motonuoma -f db/schema.sql
psql -d motonuoma -f db/duomenys.sql
psql -d motonuoma -f db/funkcijos.sql
psql -d motonuoma -f db/ataskaitos.sql
psql -d motonuoma -f db/patikra.sql
psql -d motonuoma -f db/funkciju_testai.sql
psql -d motonuoma -f db/ataskaitu_testai.sql
PGDATABASE=motonuoma sh db/lygiagreti_rezervacija.sh
```
