# Perdavimo užrašai: IGDS kursinis darbas – Motociklų nuomos IS

Data: 2026-11-30. Atlikti visi 16 plano žingsnių, abu kontroliniai taškai, sukurta bandomoji duomenų bazė (PostgreSQL 19, išgalvoti duomenys, Docker) ir padarytos pataisos po recenzijos (2026-11-21 – 2026-11-29, santrauka – 6 skyriuje). Ataskaita surinkta (`ataskaita/Brrrum_IS_ataskaita.docx` ir `.pdf`). Toliau – **gynimas 2026-12-02 (trečiadienis)**: skaidrės, klausimai – `gynimas/` (pasiruošti padeda agentas `gynimo-ruosejas`).

Šis failas skirtas naujai Claude Code sesijai: jame yra viskas, ko reikia darbui tęsti be pokalbio istorijos. Pirmiausia perskaityk jį visą, paskui `planas.md` ir `sprendimai.md` (abu – šiame aplanke) ir `CLAUDE.md` šakniniame aplanke. Sprendimai ir jų priežastys išsamiai aprašyti `sprendimai.md`; čia – tik svarbiausia ir tai, ko ten nėra.

## 1. Koks tai darbas

- Dalykas „Informacinės ir grupinio darbo sistemos“ (VU MIF, Informacinių sistemų inžinerija, I kursas, lekt. Gediminas Navickas).
- Darbas poroje: Dmitrij Kosmakov ir Antanas Čypas. Darbus jie pasiskirsto patys, Claude to nedaro.
- Užduotis: IS analizė ir projektavimas (be įgyvendinimo), užpildant šabloną `saltiniai/GrupinesUzduotiesAtaskaitosSablonas_2026_v1.docx`.
- Tema: **motociklų nuomos IS** išgalvotai įmonei UAB „Brrrūm“ (3 filialai: Vilnius, Kaunas, Klaipėda; apie 40 motociklų, 15 modelių; sezonas – balandis–spalis).
- Laboratorinio darbo ER diagrama (`saltiniai/lab-ER-diagrama.*`) – **idėjų šaltinis, o ne pagrindas**: sprendimai priimami pagal mūsų reikalavimus, o darbo lygis turi būti aukštesnis nei laboratorinio (dėstytojas leido ja naudotis).
- Dėstytojo jau priimtos Dmitrij diagramos: `saltiniai/lab-PAD-diagrama.*` (panaudos atvejai), `saltiniai/lab-DSD-diagrama.*` (DSD „0 lygis“) ir `saltiniai/lab-GANTT-diagrama.xlsx` (Ganto diagrama, 15 žingsnio pagrindas). Iš jų matyti laukiamas diagramų vaizdas ir lygis.
- Terminai: ataskaitą reikėjo pateikti 2026-11-23; 2026-11-29 gynimas nukeltas savaite (2026-11-30 – 2026-12-06), todėl Ganto diagrama pastumta 7 dienomis (`sprendimai.md`, 2026-11-29).

## 2. Kur yra failai ir kaip su jais dirbti

- Saugykla: `~/src/VU/IGDS/Kursinis darbas` Dmitrij „Mac“ kompiuteryje (git, šaka `main`, `origin` – GitHub). Dirbama su Claude Code.
- Jei sesija paleista git worktree, komituojama į worktree šaką, o Dmitrij pritarus suliejama į `main` (`git -C "<pagrindinis aplankas>" merge --ff-only <šaka>`; pagrindinis aplankas turi būti `main` šakoje ir švarus) ir išsiunčiama.
- **Šiame aplanke lygiagrečiai dirba kitos Claude sesijos** ir gali keisti tuos pačius failus. Prieš komitą peržiūrėk `git status` ir `git diff`: radęs svetimų pakeitimų, neslėpk ir neatšauk jų, o parodyk Dmitrij ir paklausk, ar komituoti kartu.
- Įprastas `git push` iš Claude Code negali paklausti prisijungimo duomenų; veikia `git -c credential.helper= -c 'credential.helper=!gh auth git-credential' push origin main`. Šaka `main` apsaugota, bet Dmitrij paskyra apsaugą apeina: GitHub tai praneša, o siuntimas pavyksta.
- Šablono `.docx` tekstas skaitomas `textutil -convert txt -stdout <failas>.docx` (įtaisyta macOS).
- Dažniausi veiksmai – per `Makefile` (sąrašas: `make`): `make local-tikrinti` (laikina PostgreSQL 19 duomenų bazė be Docker: 16 taisyklių patikrų, 24 funkcijų ir 12 ataskaitų atvejų, lygiagreti rezervacija), `make db-tikrinti` (tas pats Docker, OrbStack paleidžiamas `open -a OrbStack`), `make duomenys`, `make iliustracijos`, `make diagramos`, `make dizainas`, `make ataskaitu-pavyzdziai`, `make ataskaita`. Komandos ir duomenų bazė aprašytos `README.md`.
- PostgreSQL 19 įdiegtas per Homebrew (`/opt/homebrew/opt/postgresql@19/bin`; iki 2026-11-25 – 18), tarnyba nepaleista. Rankiniu būdu laikinas serveris paleidžiamas su `LC_ALL=en_US.UTF-8` (kitaip nestartuoja) ir tik per TCP (`-k ''`), nes laikinų failų aplanke lizdo kelias ilgesnis nei 103 baitai.
- **Ganto diagrama** (`artefaktai/15-ganto-diagrama.xlsx`) taisoma tiesiai „Excel“ programoje (taip daro ir Dmitrij). Juostas piešia sąlyginis formatavimas, ryšius – datų formulės, gairės rombą – formulė. „Quick Look“ ir macOS peržiūra sąlyginio formatavimo nerodo, todėl PNG eksportuojamas tik per „Excel“ (`make` komandos nėra): `osascript` → `tell application "Microsoft Excel"` → `open POSIX file "<kopija.xlsx>"`, `save as active sheet filename "<failas.pdf>" file format PDF file format`, `close active workbook saving no`; paskui PDF → PNG Swift scenarijumi (PDFKit, mastelis 4) ir baltų kraštų apkirpimas (40 px). Pilkos savaitės – pavyzdžio taisyklė „savaitė ≤ TODAY()“, todėl vaizdas priklauso nuo eksporto dienos. Dmitrij žymos langeliuose: „x“ – pašalinti savaitę, „+“ – pridėti, „?“ – neišspręsta. 4.2 ir 4.8 darbų trukmės įvestos skaičiumi: pakeitus UAT ar OAT, jas reikia pataisyti rankomis.
- Dėstytojo vaizdo įrašas apie testavimo atvejus: https://www.youtube.com/watch?v=VQZuImH-Gw8 (nuorašas – automatiniai subtitrai; atidaryti įtaisytoje naršyklėje, slapukus atmesti, „Show transcript“). Pagrindinės mintys: pakanka poros funkcinių ir vieno nefunkcinio reikalavimo; laukiamas rezultatas – trumpai, bent vienas sakinys kiekvienam žingsniui.
- Paskaitų skaidrės – `saltiniai/paskaitu_skaidres/`. `pdftotext` nėra; PDF tekstas ištraukiamas Swift scenarijumi (PDFKit: `PDFDocument(url:)`, `page(at:).string`; scenarijų laikyti laikinų failų aplanke). Diagramas geriau peržiūrėti paveikslu (`page.thumbnail(of:for:)` → PNG). Kurios skaidrės tinka kuriam žingsniui – `planas.md`.

## 3. Darbo taisyklės (privalomos, jas nustatė Dmitrij)

1. **Komituojama tik Dmitrij patikrinus ir aiškiai pritarus.** Parodyk, kas pasikeitė, ir lauk „ок“.
2. **Visi dokumentai suderinti.** Pakeitus faktą, iš karto atnaujinami visi failai, kuriuose jis yra: artefaktai, `.drawio`, `planas.md`, `sprendimai.md`, `README.md`, `db/*.sql`, `db/generuoti_duomenis.py`, `ataskaita/ataskaita.md` (ataskaitos tekstas – atskira artefaktų kopija). Prieš atsakant visos vietos surandamos `grep`.
3. **Nieko neišgalvoti.** Faktai apie konkurentus ir rinką – tik patikrinti šaltiniuose; ko nežinai, rašyk „nėra duomenų“.
4. Rusiškai kalbama tik su Dmitrij (jo gimtoji kalba); su kitais (Antanu, dėstytoju) ir kai neaišku, kas rašo, – lietuviškai. Agentai ataskaitas rašo lietuviškai, kitomis kalbomis – tik jei užduotyje to aiškiai paprašyta. Viskas, kas rašoma į saugyklą (artefaktai, `planas.md`, `sprendimai.md`, `README.md`, šis failas, komitų pranešimai), – lietuviškai. Išimtis – `CLAUDE.md` (angliškai).
5. Apipavidalinimas: datos `yyyy-mm-dd`; diagramos simetriškos (išlygintos horizontaliai ir vertikaliai); **kiekviena diagrama ir paveikslas turi pavadinimą**.
6. Reikalavimų numeriai (FR 1.2.1–FR 1.2.5 – funkciniai, NFR 1.3.1.1–NFR 1.3.5.2 – nefunkciniai, PR 1.6.1–PR 1.6.4 – perspektyviniai: tipo žymė ir šablono skyriaus numeris, atskirti tarpu) suteikiami vieną kartą ir nekeičiami; skaičius tekste be žymės – visada skyriaus numeris. Pagal juos susiejamos diagramos, funkcijos ir testai.
7. Sprendimai įrašomi į `sprendimai.md` **tik lietuviškai**, su data; seni įrašai neperrašomi (santrumpos: FR – funkcinis reikalavimas, TP – techninė priežiūra).
8. Terminai: „grąžinimas į kitą filialą“ ir „grąžinimas į tą patį filialą“. **„Vienos krypties nuomos“ nevartoti**: ją lengva suprasti priešingai.
9. Einama plano žingsniais; kiekviename žingsnyje pirmiausia aptariama, paskui įrašoma į artefaktą.
10. **Ataskaitos tekste šablonu nesiremiama** („šablonas prašo“, „pagal šabloną“): sprendimai pagrindžiami iš esmės, o apribojimai (kas daroma įgyvendinimo ir testavimo etapuose) įvertinami ir aprašomi objektyviai (nuo 2026-11-24).
11. Kodo šriftu (atvirkštinėmis kabutėmis) žymimi funkcijų ir kintamųjų vardai, SQL tipai, apribojimai ir raktai (`PK`, `FK`, `NOT NULL`, `UNIQUE`, `CHECK`, `DEFAULT …`), kardinalumas (`1:N`), `true`/`false`, formulės; lentelių ir stulpelių pavadinimai bei būsenų reikšmės – lietuviškose kabutėse („Galioja iki“, „rezervuota“). Taip ir artefaktuose, ir `ataskaita.md`.
12. Aplankų struktūra (nuo 2026-11-29): failas laikomas prie žingsnio, kuriame naudojamas; įrankiai – tik `irankiai/`; scenarijų ir SQL failų pavadinimuose žodžiai skiriami `_`, artefaktų, aplankų ir paveikslų – `-`.

**Kaip vyksta aptarimas.** Claude pokalbyje siūlo formuluotes lietuviškai su paaiškinimais pokalbio kalba (su Dmitrij – rusiškai) ir neišspręstų klausimų sąrašu, į failus nieko nerašo. Dmitrij komentuoja punktais; **nekomentuoti punktai laikomi priimtais**. Frazė „делай правки“ leidžia rašyti į failus, bet ne komituoti: po pataisų parodyti, kas pasikeitė, ir laukti „ок“. Prieš rodant rezultatą sutikrinti skaičius ir faktus tarp reikalavimų (pvz., 5 žingsnyje atsako laikas buvo nurodytas 100 vartotojų, o pasiekiamumas – 300; suvienodinta iki 300). Jei braižant teko nukrypti nuo suderinto (pvz., 9 žingsnyje užimtumo tikrinimas perkeltas į P1), tai aiškiai pasakyti ir paaiškinti: pagrįstus nukrypimus Dmitrij priima.

## 4. Saugyklos struktūra

Aplankai pagal paskirtį (nuo 2026-11-29; atitikmenys „buvo → dabar“ – `sprendimai.md`, 2026-11-29): `artefaktai/` – darbo turinys, `db/` – bandomoji duomenų bazė, `irankiai/` – visi scenarijai, `ataskaita/` – ataskaita, `gynimas/` – gynimo medžiaga (nuo 2026-11-30), `projektas/` – planas, sprendimų žurnalas ir šis failas.

| Kelias | Kas tai |
|---|---|
| `README.md`, `CLAUDE.md`, `Makefile` | Projekto ir aplankų aprašas; nurodymai Claude Code (angliškai); greitas paleidimas (`make` – sąrašas) |
| `projektas/planas.md`, `sprendimai.md`, `HANDOFF.md` | 16 žingsnių planas, grafikas, skaidrės pagal žingsnius; sprendimų žurnalas (senuose įrašuose lieka to meto keliai); šis failas |
| `artefaktai/01-…04-*.md` | 1–6 žingsniai: sritis ir tikslai, vartotojai, analogai (4: Bikerent, KuBa Motors, RideRent, RentSyst), reikalavimai FR, NFR, PR |
| `artefaktai/03-analogai-uzrasai.md` | Pradinė Dmitrij rinkos apžvalga (8 Lietuvos svetainės); į ataskaitą neperkeliama |
| `artefaktai/07-panaudos-atvejai.*` | PA1–PA22, «include»/«extend», diagrama (1.4; ovaluose – PA numeriai) |
| `artefaktai/08-loginis-er.*`, `08-buvimo-vietos-taisykle.*` | Loginė ER (Čeno žymėjimas, 1.5.2), buvimo vietos taisyklės iliustracija |
| `artefaktai/09-dsd.*` | DSD „0 lygis“ (1.5.1): E1–E3, P1–P7, DS1–DS8, 50 srautų |
| `artefaktai/10-lenteles.md`, `10-fizinis-er.*` | 18 lentelių su apribojimais (2.2.2), 29 ryšiai, fizinė ER („varnos pėdos“, 2.1.2) |
| `artefaktai/11-strukturine-schema.*` | Funkcijų struktūrinė schema (2.1.1) |
| `artefaktai/12-funkcijos.md`, `12-sutapimas.*`, `12-lygiagreti-rezervacija.*`, `12-pavelavimas.*` | Trys funkcijos, transakcijos ir užraktai (2.2.1); taisyklių iliustracijos (generuoja `irankiai/iliustracijos.py`) |
| `artefaktai/12-ataskaitu-pavyzdziai/` | 7 PA21 statistinių ataskaitų pavyzdžiai (PDF ir PNG, „2 priedas“; `make ataskaitu-pavyzdziai`) |
| `artefaktai/13-dizainas.md`, `13-dizainas/` | Dizainas (2.3.1, 2.3.2): maketai EKRANAS01–EKRANAS05 (HTML, `stilius.css`, PNG 360 ir 1280 px), `ekrano-nuotraukos/` – 10 konkurentų svetainių nuotraukų (1512 px pločio) |
| `artefaktai/14-testavimas.md` | Testavimo tikslai, testuojamų reikalavimų lentelė, TA1–TA4 (3.1, 3.2) |
| `artefaktai/15-ganto-diagrama.*` | Ganto diagrama (1.1.5), projekto pradžia 2026-09-28 |
| `artefaktai/16-atsekamumo-matrica.md` | Atsekamumo matrica: A (PA1–PA22), B (14 NFR), C (atvirkštinės patikros); A ir B – „1 priedas“ |
| `db/` | `schema.sql`, `duomenys.sql` (generuoja `generuoti_duomenis.py`, rankomis neredaguoti), `patikra.sql` (16 patikrų), `funkcijos.sql`, `funkciju_testai.sql` (24 atvejai), `ataskaitos.sql`, `ataskaitu_testai.sql` (12), `ataskaitu_pavyzdziai.sql`, `lygiagreti_rezervacija.sh`, `docker-compose.yml` |
| `irankiai/` | `surinkti.py` (`.docx` surinkimas), `word.sh` (Word: laukai, turinys, PDF), `pdf_nuorodos.swift` (PDF vidinės nuorodos), `ikona.swift` (failų piktogramos po paveikslais), `iliustracijos.py`, `ataskaitu_pdf.py` ir `pdf_png.swift` (ataskaitų pavyzdžiai), `eksportuoti_dizaina.mjs` (maketų PNG), `skaidriu_perziura.py` (gynimo skaidrių peržiūra), `gynimo_diagramos.py` (diagramų kopijos gynimo skaidrėms), `gynimo_ganto.py` (10 minučių versijos Ganto diagramos dalys), `skaidres_pptx.py` (10 minučių skaidrės PPTX formatu su paspaudimų animacijomis, `make gynimo-pptx`) |
| `ataskaita/` | `ataskaita.md` (tekstas), `sablono-kopija.docx`, `Brrrum_IS_ataskaita.docx` ir `.pdf` (surenkami, rankomis netaisyti) |
| `gynimas/` | Gynimo medžiaga (į ataskaitą neįeina): keturių skaidrių versijų šaltiniai (`skaidres-1/`, `skaidres-2/` „Dvi kelionės“, `skaidres-3/` „Techninio projekto suderinimas“ – pagrindinė, daroma pagal scenarijų: duomenų srautų diagrama auga nuo mažiausios sistemos iki visos; `skaidres-4/` – 10 minučių versija, kuri ir rodoma gynime (pranešimui – 10 min.); skaidrės kuriamos „Claude“ skaidrių artefaktuose, nuorodos – `gynimas/README.md`), `diagramos/` (diagramų kopijos skaidrėms, `make gynimo-diagramos`), `vaizdai.json`, `gynimo-klausimai.html`, `scenarijus.md` (gynimo kalbos scenarijus, pagal jį daromos skaidrės); peržiūra – `irankiai/skaidriu_perziura.py` |
| `saltiniai/` | Šablonas, laboratorinio darbo ER, dėstytojo priimti PAD, DSD ir Ganto pavyzdžiai, skaidrės (nekeisti) |
| `.claude/agents/` | Pagalbiniai agentai (nuo 2026-11-27; nurodymai ir ataskaitos lietuviškai, rusiškai – tik jei užduotyje to aiškiai paprašyta). Tik skaito: `auditorius` (kopijų nuoseklumas), `recenzentas` (dėstytojo akimis), `gynimo-ruosejas` (klausimai gynimui), `redaktorius` (lietuvių kalba). `tikrintojas` paleidžia `make` patikras ir surinkimą, šaltinių netaiso. `vykdytojas` perkelia jau priimtą sprendimą į visas kopijas savo worktree (šaka nuo `main`; nekomituoti pagrindinio aplanko pakeitimai ten nepatenka). Niekas iš jų nekomituoja ir nesiunčia |

## 5. Pagrindiniai modelio sprendimai (trumpai; išsamiai – `sprendimai.md`)

- **Vaidmenys:** klientas, filialo darbuotojas, administratorius (vadovas). Klientas be paskyros galimas (rezervaciją už jį sukuria darbuotojas); darbuotojui paskyra privaloma, filialo darbuotojas visada priskirtas filialui.
- **Funkciniai reikalavimai:** FR 1.2.1 Motociklų paieška, FR 1.2.2 Rezervacija ir jos valdymas, FR 1.2.3 Išdavimas ir grąžinimas, FR 1.2.4 Techninė priežiūra, FR 1.2.5 Parko administravimas ir ataskaitos; kiekvienas – iki 3 sakinių. Nefunkcinių – 14, perspektyvinių – 4 (PR 1.6.1–PR 1.6.4; į diagramas, duomenų modelį ir testus jie neįtraukiami).
- **Užimtumas:** nuoma, techninė priežiūra ir perkėlimas – užimtumo laikotarpiai. Naujas laikotarpis nesutampa su kitais, prasideda ten, kur motociklas bus jo pradžioje, ir baigiasi ten, kur prasideda kitas laikotarpis (buvimo vietos taisyklė). Užimtumą tikrina tik P1 (`tikrintiUzimtuma`, PA6); funkcija tik tikrina, o transakciją ir užraktą valdo operacija (PA2, PA4, PA11, PA22).
- **Nuomos laikotarpis:** pradžia – planuota; pabaiga – grąžinimo laikas, jei grąžinta (anksčiau ar vėliau), o vykstančios – vėlesnis iš planuotos pabaigos ir dabarties.
- **Tarifas:** nuomai priskiriamas modelio tarifas, galiojantis **rezervacijos dieną**; tarifas, pagal kurį jau yra rezervacijų, nekeičiamas – uždaromas data „Galioja iki“ ir sukuriamas naujas. Kaina = planuoto laikotarpio paros (apvalinant aukštyn, ≥ 1) × paros kaina + bauda; ankstesnis grąžinimas kainos nemažina, užstatas į kainą neįeina. Baudos pakopos nekaupiamos, paskutinė atvira.
- **Vairuotojo pažymėjimas** tikrinamas rezervuojant ir išduodant (PA9 «include» PA7): klientas turi būtent modelio kategoriją, galiojančią visą nuomos laikotarpį. Kuri kategorija apima kurią, sistema nesaugo.
- **Išdavimo ir grąžinimo filialai** pasirenkami rezervuojant; grąžinti į kitą filialą – pakeisti rezervaciją (PA4). Išduodant ir grąžinant fiksuojama rida ir būklė.
- **Fizinis modelis:** tik standartiniai SQL tipai, DBVS nenurodoma; diagramoje – tik raktas, pavadinimas, tipas; pavadinimai „žmoniški“ (`schema.sql` – dvigubose kabutėse); surogatinis „ID“, išskyrus Kategoriją („Kodas“).
- **Bandomieji duomenys:** viskas lietuviškai; tikri modeliai (Ducati 4, BMW 4, Honda 4, Yamaha 3), apytikslės charakteristikos; vardai „Klientas / Darbuotojas / Administratorius“ + numeris, el. paštas `vardas_pavarde@gmail.com`; adresai ir telefonai išgalvoti.
- **Statistinės ataskaitos (PA21):** pajamos, rezervacijų kanalai, pavėluoti grąžinimai, grąžinimai į kitą filialą ir filialų balansas, motociklų naudojimas; skaičiuojamos iš jau saugomų duomenų. Užimtumas – PA20 (EKRANAS05).

**Ko iš naujo nesiūlyti** (visa tai jau aptarta ir nuspręsta):
- Kliento registracija ir prisijungimas – atskiro FR, PA ir funkcijos nėra (autentifikacija numanoma); nesėkmingų prisijungimų žurnalas ir paskyros blokavimas pašalinti 9 žingsnyje.
- Kontrastas pagal WCAG, neleistinų veiksmų bandymų žurnalas NFR 1.3.5.1, didžiausias ekrano plotis – sąmoningai neįtraukti. 1.3.2 (4) ir 1.3.4 (3) grupėse reikalavimų daugiau, nei pataria šablonas, – taip nuspręsta.
- Automobilių, autobusų ir sunkvežimių nuoma į 1.6 neįtraukta – tai tik modelio išplečiamumo pavyzdys.
- Ataskaitoje aprašomi visi 4 analogai.
- Ne kiekvienas PA turi TA (PA5, PA15, PA16–PA22 tikrinami testuojant pagal PA) – tai ne spraga.
- `EXCLUDE` (PostgreSQL) niekur neminimas; SQLite bandomajai duomenų bazei atmesta (netikrina tipų ir ilgių, FK išjungti, nėra IDENTITY).
- Ganto diagramoje: programavimas sezono metu ir paleidimo susiejimas su ne sezonu atmesti; perėjimas staigus, lygiagretus atmestas.
- Po diagramomis ataskaitoje paliekamos abi nuorodos – į `.drawio` (diagrams.net peržiūra) ir į `.png`.
- Ataskaitų pavyzdžių aplanko numeris `12-` – žingsnio numeris (kaip `12-funkcijos.md`), konflikto nėra.

## 6. Būsena ir pataisos po 2026-11-20

**2026-11-20** baigtas 16 žingsnis ir antrasis kontrolinis taškas (`artefaktai/16-atsekamumo-matrica.md`). Bet kokia teksto pataisa daroma `ataskaita/ataskaita.md` ir atitinkamame artefakte, paskui ataskaita perrenkama (`make ataskaita`).

Pataisos (išsamiai – `sprendimai.md`):
- 2026-11-21: ataskaitos stilių sistema, lentelių pavadinimai po lentele, be nuorodų į paskaitas ir laboratorinį darbą, 4 taisyklių iliustracijos.
- 2026-11-24 – 11-25: TA „Pradiniai duomenys“ ir „Sąlygos po“ – sąrašais, su lentelėmis ir susijusiomis lentelėmis; užsakovas pervadintas į UAB „Brrrūm“; be nuorodų į šabloną; duomenų bazė perkelta į PostgreSQL 19.
- 2026-11-27 – 11-28: pagalbiniai agentai; recenzento pastabos: pažymėjimas tikrinamas ir išduodant (PA9 «include» PA7, srautas P3 → DS4, TA2 6 žingsnis), PA21 ataskaitų turinys ir funkcijos (`db/ataskaitos.sql`, „2 priedas“), pastraipa „Kodėl ne paruošta SaaS sistema“, staigus perėjimas ir duomenų perkėlimas iš „Excel“ (Ganto 5.2 prieš paleidimą), nuomos būsenų perėjimai, Motociklo tipo „Pavadinimas EN“, pašalinti Kategorijos „Aprašymas“ ir Kliento „Gimimo data“, didesnės ER ir DSD, gulsti puslapiai siauromis paraštėmis.
- 2026-11-29: reikalavimo lentelėje – numeris be „Nr.“; taisyklė „filialo darbuotojas visada priskirtas filialui“ (patikra Nr. 16); panaudos atvejų ovaluose – PA numeriai; Ganto diagrama pastumta savaite; saugyklos aplankai pertvarkyti (4 skyrius); patikrintos visos ataskaitos nuorodos ir pataisyta PDF nuorodų paskirties vieta; šaltinių sąrašas numeruojamas [1], [2], …; šis failas išverstas į lietuvių kalbą ir sutrumpintas.
- 2026-11-30: gynimas paskirtas 2026-12-02; gynimo medžiaga – naujame aplanke `gynimas/` (skaidrių versijos, klausimai); gynimo kalbos scenarijus – `gynimas/scenarijus.md` (gynimas kaip techninio projekto suderinimo posėdis); pagal jį – trečioji skaidrių versija `gynimas/skaidres-3/` su augančia duomenų srautų diagrama (kopijos `gynimas/diagramos/`, originalai nekeisti).
- 2026-12-01: pranešimui skiriama 10 min. be klausimų – 10 minučių tekstas `gynimas/scenarijus.md` 3 skyriuje, skaidrės `gynimas/skaidres-4/` (atskiras artefaktas); pilna versija paliekama.

## 7. Techninės pastabos

**Ataskaitos surinkimas.** Šablonas `saltiniai/` nekeičiamas – dirbama su kopija `ataskaita/sablono-kopija.docx`: iš jos imamas titulinis lapas, turinys, stiliai ir poraštės, visa kita sugeneruoja `irankiai/surinkti.py` (tik standartinė Python biblioteka; `ataskaita.md` sintaksė – jo pradžioje). Paskui `irankiai/word.sh` (AppleScript): uždaro jau atidarytą ataskaitą neišsaugojęs, atnaujina laukus ir turinį, išsaugo `.docx` ir PDF; jei Word neatsako, macOS lange leisti valdyti Word. Rankiniai `.docx` pakeitimai perrenkant dingsta. Į ataskaitą neperkeliama: tarnybinės eilutės, skyriai „Savikontrolė“, „Aprėpties patikrinimas“, „Pagalbinė lentelė darbui“, „Palyginimas su laboratoriniu darbu“, nuorodos į laboratorinį darbą ir žingsnių numeriai; nuorodos į artefaktų failus pakeistos skyrių numeriais. Šablono kopijoje pataisyta: 1 skyrius nebuvo numeruojamas, 3 lygio antraštė neturėjo „neatskirti nuo kitos“, 4 lygio antraštės pateko į turinį (dabar turinys – 1–3 lygiai). Stiliai – `STYLES` (`surinkti.py`), tiesioginio formatavimo tekste nėra. Pavadinimai – po paveikslu ir po lentele, centre („N pav. …“, „N lentelė. …“). Gulsti puslapiai: DSD, struktūrinė schema, fizinė ir loginė ER, matricos A lentelė.

**Nuorodos.** Vidines nuorodas (skyriai, FR/NFR/PR, PA, TA, P, DS, E, EKRANAS, paveikslai, lentelės, šaltiniai, priedai) sudeda `surinkti.py`. Word for Mac eksportuodamas PDF dalį jų sugadina, todėl `word.sh` paleidžia `irankiai/pdf_nuorodos.swift`: jis pagal nuorodos tekstą randa tikrąjį tikslą ir kiekvienai nuorodai nustato vietą puslapyje (12 pt virš tikslo, paveikslui – jo viršus); neradęs – klaida. Po paveikslais – piktogramos ir nuorodos į šaltinio failus viešoje GitHub saugykloje (`main`): `.drawio` atidaromas diagrams.net peržiūroje, kiti – GitHub puslapyje. Todėl failai turi būti išsiųsti ir nepervadinti; PDF faile piktogramos nėra nuorodos (spaudžiami failų pavadinimai po jomis). OLE įterpiniai atmesti – Word for Mac jų neatidaro.

**Diagramos.** 07–11 `.drawio` pradžioje sugeneruoti scenarijais (jų saugykloje nėra), toliau taisomi draw.io programoje. ER diagramos eksportuojamos masteliu 1,5: esant 2, drawio parašo „tile memory limits exceeded“ ir tyliai nenupiešia apatinės dalies. Po kiekvieno eksporto atidaryk PNG ir patikrink, ar jis pilnas. Taisyklių iliustracijų datos ir laikai kopijuoja `12-funkcijos.md` pavyzdžius: pasikeitus pavyzdžiui, taisomas `irankiai/iliustracijos.py`, ne `.drawio`.

**Bandomieji duomenys ir TA.** Duomenų būsena – 2026-11-19 12:00, „po visų TA“ (pvz., 631 ir 632 nuomos jau užbaigtos); TA aprašo būseną, kurią testuotojas paruošia prieš TA, ir su `duomenys.sql` nelyginama. Svarbūs atvejai: grąžinimai į kitą filialą (~15 %), vėlavimai su bauda ir be jos, CB125R 2025 tarifas be pakopų, NC750X 2026 pakopa nuo 0 val., Panigale V2 tarifo keitimas 2026-07-01, klientas 26 su A kategorija iki 2027-05-10 ir 2027 m. balandžio rezervacija (nuoma 642), klientai 35–36 be motociklų kategorijų (tik B), 2 vykstančios nuomos (633, 634), nurašytas motociklas 30, pavėluotas grąžinimas ir laukęs klientas (631, 632, G 310 R, Vilnius; atskiras atsitiktinių skaičių generatorius, todėl kiti duomenys nepasikeitė), dvi vienu metu pateiktos rezervacijos (`db/lygiagreti_rezervacija.sh`). Pasikeitus kainos formulei, taisomas generatorius, `funkcijos.sql` ir patikra Nr. 10.
- TA1 – kliento 8 rezervacijos 655 keitimas (CB500 Hornet 52 UVE) ir techninė priežiūra (`tikrintiUzimtuma`).
- TA2 – kategorija: klientai 33 (A1), 35 (be kategorijų ir paskyros – rezervuoja darbuotojas), 26 (A iki 2027-05-10, riba – nuoma iki 05-10), F 900 R 26 HUN Vilniuje (`tikrintiKlientoTeise`); 6 žingsnis – išdavimas 2027-05-09. Pagal TA2 sudaryti EKRANAS01–EKRANAS03 maketai, todėl jis lieka Vilniuje.
- TA3 – pavėluotas grąžinimas 631/632 (G 310 R): rida mažesnė už išdavimo, bauda tiksliai ties 3 val. riba (`skaiciuotiKaina`).
- TA4 – dvi vienu metu pateiktos rezervacijos F 900 R 84 VZL (vienintelis Kaune), vykdoma automatizuotai.
- Klientas rezervuoja modelį, ne motociklą, todėl konkretus motociklas TA gaunamas keičiant savo rezervaciją arba renkantis modelį, kurio filiale yra vienas motociklas. Laukiami pranešimai sutikrinti su funkcijomis laikinoje duomenų bazėje.
