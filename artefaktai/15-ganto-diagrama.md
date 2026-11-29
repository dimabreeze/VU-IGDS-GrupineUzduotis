# 15. Sistemos kūrimo terminai (Ganto diagrama)

Medžiaga ataskaitos skyriui 1.1.5 „Sistemos kūrimo terminai“.

**Būsena:** baigta 2026-11-20. Papildyta 2026-11-28: duomenų perkėlimas išbandomas iš anksto, 5.2 perkeltas tiesiai prieš paleidimą, pridėta perėjimo strategija; 1.1.5 tekstas pertvarkytas pagal etapus, mokymai palaipsniui. Pakeista 2026-11-29: gynimas nukeltas savaite, todėl visas grafikas pastumtas 7 dienomis (projekto pradžia 2026-09-28), trukmės nepakeistos.

Šaltinis: `artefaktai/15-ganto-diagrama.xlsx`, paveikslas: `artefaktai/15-ganto-diagrama.png`.

![Motociklų nuomos IS kūrimo kalendorinis grafikas](15-ganto-diagrama.png)

*Motociklų nuomos IS kūrimo kalendorinis grafikas (Ganto diagrama)* (paveikslo numeris bus suteiktas surenkant ataskaitą)

## Ataskaitos tekstas

Sistemos kūrimo grafikas apima visus šešis IS kūrimo etapus. Projektas pradedamas 2026-09-28 ir trunka 90 savaičių (iki 2028-06-18):

* **Analizė** – 6 savaitės (2026-09-28 – 2026-11-08). 
* **Projektavimas** – 4 savaitės (2026-11-09 – 2026-12-06); techninis projektas suderinamas su užsakovu 2026-11-30 – 2026-12-06 savaitę. 
* **Programavimas** – 9 savaitės (2026-12-07 – 2027-02-07):
  - kuriama duomenų bazė, serverio dalis ir sąsaja;
  - parengiami žinynų ir duomenų perkėlimo scenarijai. Jie išbandomi su senos sistemos (bendros filialų „Excel“ lentelės) kopija: scenarijus atmeta eilutes, kuriose trūksta privalomų kliento duomenų, ir rezervacijas, kurios sutampa su jau perkeltomis (tikrinama funkcija `tikrintiUzimtuma`); atmestas eilutes filialų darbuotojai sutvarko lentelėje.
* **Testavimas** – 14 savaičių (2027-02-01 – 2027-05-09), pradedamas paskutinę programavimo savaitę:
  - sistemos testavimas pagal panaudos atvejus,
  - naktiniai automatiniai testai,
  - priėmimo bandymai su filialų darbuotojais (UAT) – su perkeltais duomenimis,
  - eksploatacinis priėmimo testavimas (OAT),
  - programuotojai taiso klaidas nuo pirmos testavimo dienos iki OAT pabaigos.
* **Diegimas** – 5 savaitės (2027-05-10 – 2027-06-13):
  - paruošiama gamybinė infrastruktūra;
  - mokomi darbuotojai. Mokymai vyksta palaipsniui: kiekviename filiale atskirai, nedidelėmis grupėmis, kad nė vienas filialas nesustotų dirbti, nes diegiama jau prasidėjus nuomos sezonui. Vienam darbuotojui mokymas trunka ne ilgiau kaip 3 valandas (NFR 1.3.2.2), o per 2 savaites apmokomi visų trijų filialų darbuotojai. Naudotojo dokumentacija rengiama nuo savaitės prieš mokymus iki jų pabaigos;
  - paskutinę savaitę prieš paleidimą sistema įdiegiama gamybinėje aplinkoje ir perkeliami duomenys, įskaitant mokymų metu į lentelę įrašytas rezervacijas; po perkėlimo lentelė nebepildoma;
  - sistema paleidžiama 2027-06-07 – 2027-06-13. Pasirinktas staigus perėjimas: nuo paleidimo dienos rezervacijos priimamos tik sistemoje. Lygiagretus perėjimas atmestas, nes pildant dvi rezervacijų vietas vėl atsirastų dvigubos rezervacijos – pagrindinė problema, kurią sistema sprendžia. Riziką mažina išbandytas duomenų perkėlimas, priėmimo bandymai su perkeltais duomenimis ir garantinė priežiūra, per kurią sezono metu kritinės klaidos ištaisomos per 1 darbo dieną (NFR 1.3.4.3).
* **Veikimas ir priežiūra** – 53 savaitės (2027-06-14 – 2028-06-18). 52 savaites vyksta garantinė priežiūra; ji apima visus metus, taigi ir visus nuomos sezono mėnesius (2027 m. birželį–spalį ir 2028 m. balandį–gegužę), todėl per ją patikrinamas metinis pasiekiamumas (NFR 1.3.3.2) ir klaidų taisymo bei atnaujinimų terminai (NFR 1.3.4.3). Paskutinę savaitę parengiama projekto užbaigimo ataskaita.

Kiekvienas etapas baigiamas kontroliniu tašku (◆), kuris pažymėtas pirmojoje savaitėje po etapo pabaigos: užsakovas patvirtina reikalavimų specifikaciją, techninį projektą, priimtą sistemą ir projekto užbaigimą, o projekto vadovas – programavimo pabaigą ir sistemos paleidimą.

## Kaip sudaryta

- **Pagrindas** – dėstytojo patvirtintas pavyzdys `saltiniai/lab-GANTT-diagrama.xlsx`: tos pačios skiltys (Veikla, Atsakingas, Pradžia, Trukmė (sav.), Pabaiga), savaitiniai stulpeliai, spalvos, kontroliniai taškai ◆ ir projekto suvestinė apačioje.
- **Be savos antraštės:** pavyzdyje buvo pavadinimas ir eilutė „Atliko“. Grafikas yra ataskaitos dalis, todėl pavadinimas pateikiamas paveikslo pavadinime, o ne pačiame grafike.
- **Juostos piešiamos sąlyginiu formatavimu**, kaip pavyzdyje: darbo juosta (mėlyna) – kai trukmė įvesta skaičiumi, etapo juosta (violetinė) – kai trukmė apskaičiuojama formule. Kaip ir pavyzdyje, savaitės iki šios dienos (`TODAY()`) nuspalvintos pilkai, todėl paveikslas priklauso nuo eksporto dienos.
- **Ryšiai tarp darbų – pradžios datų formulėse.** Pabaiga = pradžia + trukmė × 7 − 1. Dažniausias ryšys – „pabaiga–pradžia“ (darbas pradedamas kitą dieną po ankstesnio pabaigos), lygiagretūs darbai turi tą pačią pradžią. Etapo pradžia ir pabaiga – mažiausia ir didžiausia jo darbų data. Pakeitus projekto pradžią arba kurio nors darbo trukmę, visos datos ir juostos persiskaičiuoja.
- **Kontrolinis taškas** – kitą dieną po etapo pabaigos (pirmadienį), todėl jo ženklas ◆ yra pirmojoje savaitėje po etapo. Ženklą deda formulė pagal taško datą (pavyzdyje jis buvo įrašytas ranka). Kontrolinio taško pavadinimas parašytas raudonai, kaip ir ženklas, kad taškai išsiskirtų iš darbų.
- **Laiko ašis su pertrauka „...“:** nuo 2026 m. rugsėjo iki 2027 m. liepos rodoma kiekviena savaitė, po pertraukos – paskutinės projekto savaitės (2028 m. gegužė–birželis). Taip grafikas telpa viename lape, o veikimo ir priežiūros etapo pabaiga matoma.
- **Atsakingi nurodyti vaidmenimis**, kaip pavyzdyje (projekto vadovas, sistemų analitikai, architektas ir kt.).

Ne iš eilės vienas po kito einantys ryšiai:

| Darbas | Pradžia | Kodėl |
|---|---|---|
| 1.5 | Savaite vėliau nei 1.4 | Panaudos atvejai ir diagramos braižomi, kai dalis reikalavimų jau suformuluota |
| 3.3, 3.4 | Kartu su 3.2 | Duomenų bazės schema jau suprojektuota (2.1), todėl operacijas ir scenarijus galima kurti iš karto |
| 3.5 | Savaite vėliau nei 3.2, baigiasi kartu su 3.3 | Sąsajai reikia serverio dalies sąsajų, kurias ji kviečia |
| 3.6 | Paskutinės trys 3.3 savaitės | Prieiga pagal vaidmenis ir duomenų apsauga diegiama į jau sukurtas operacijas |
| 3.7 | Paskutinės dvi 3.3 savaitės | Aktualūs duomenys parengiami programavimo pabaigoje, kad su jais vyktų testavimas ir priėmimo bandymai |
| 4.1 | Paskutinė 3.3 savaitė | Testavimo atvejai patikslinami pagal beveik baigtą sąsają, kad testavimas prasidėtų iš karto |
| 4.2, 4.3, 4.4, 4.5, 4.8 | Kitą dieną po 3.3 pabaigos | Testuojama sukurta sistema; programuotojai klaidas taiso nuo pirmos testavimo dienos |
| 4.6 | Po naktinių testų (4.4, 4.5) | Priėmimo bandymai – su sistema, kuri praėjo sistemos ir naktinius testus |
| 4.7 | Po 4.6 | Eksploatacinis priėmimas – kai naudotojai sistemą priėmė |
| 4.2, 4.8 | Baigiasi kartu su 4.7 | Integracinis testavimas ir klaidų taisymas tęsiasi, kol keičiama sistema – iki OAT pabaigos |
| 5.4 | Po 5.1 | Darbuotojai mokomi bandomojoje aplinkoje su išbandytu scenarijumi perkeltais duomenimis, palaipsniui – po filialą ir nedidelėmis grupėmis, kad filialai nesustotų dirbti |
| 5.3 | Savaite anksčiau už 5.4, baigiasi kartu su ja | Dokumentacija pradedama prieš mokymus ir papildoma mokymuose išryškėjusiomis sudėtingomis vietomis |
| 5.2 | Po 5.4, iš karto prieš 5.5 | Sistema įdiegiama ir duomenys perkeliami paskutinę savaitę prieš paleidimą, todėl perkeliamos ir mokymų metu į „Excel“ lentelę įrašytos rezervacijos; po perkėlimo lentelė nebepildoma |
| 5.5 | Po 5.2 ir 5.3 | Paleidžiama iš karto po duomenų perkėlimo, kai darbuotojai apmokyti ir dokumentacija baigta |

## Kodėl tokie terminai

- **Projekto pradžia 2026-09-28** parinkta taip, kad techninio projekto suderinimas (2.5) būtų 2026-11-30 – 2026-12-06 savaitę – kai vyksta šio darbo gynimas.
- **Programavimas** (3.2–3.6) trunka 9 savaites, nes sistema nedidelė: 18 lentelių, 7 procesai, 22 panaudos atvejai. Serverio daliai skirta 8 savaitės, sąsajai – 7: maketai parengti 5 pagrindiniams ekranams (EKRANAS01–EKRANAS05), o formų reikia visiems panaudos atvejams, taip pat administratoriaus (PA16–PA22).
- **Vienetų testai ir kodo peržiūros** atskiru darbu nerodomi: tai neatskiriama programavimo dalis.

## Naktiniai testai

4.4 ir 4.5 vykdomi kartu su sistemos testavimu ir iki priėmimo bandymų (8 savaitės).

| Darbas | Kas tikrinama | Reikalavimas |
|---|---|---|
| 4.4 Naktiniai testai | Pasiekiamumas: kas minutę vykdomi paieškos ir rezervacijos scenarijai, ≥ 99 % sėkmingų per naktį | NFR 1.3.3.2 |
| | Atsako laikas esant 300 vienu metu dirbančių vartotojų apkrovai | NFR 1.3.3.1 |
| | Funkcinė regresija: automatizuoti testavimo atvejai TA1–TA4, įskaitant vienalaikes rezervacijas | FR 1.2.1–FR 1.2.4, NFR 1.3.3.3 |
| | Duomenų taisyklės, kurių neužtikrina duomenų bazės apribojimai (kaip `darbas/patikra.sql`) | FR 1.2.2–FR 1.2.5 |
| | Prieiga pagal vaidmenis: klientas neatidaro kito kliento rezervacijos tiesiogine nuoroda | NFR 1.3.5.1 |
| | Nukreipimas iš HTTP į HTTPS | NFR 1.3.5.2 |
| | Sąsajos ekrano nuotraukos 360 ir 1280 px pločio, palyginamos su ankstesnės nakties; LT ir EN vertimų pilnumas | NFR 1.3.1.1, NFR 1.3.2.1 |
| 4.5 Atkūrimo ir saugumo testai atskirame sistemos egzemplioriuje | Atkūrimas iš paskutinės atsarginės kopijos ne ilgiau kaip per 4 val. | NFR 1.3.4.1 |
| | Saugumo skenavimas: žinomos pažeidžiamumos naudojamose bibliotekose ir automatinis žiniatinklio pažeidžiamumų skenavimas | NFR 1.3.5.2 |

Atkūrimas ir saugumo skenavimas vykdomi atskirame egzemplioriuje, nes pagrindiniame jie trukdytų pasiekiamumo matavimui: sistema būtų laikoma nepasiekiama ne dėl klaidos, o dėl paties testo. Naktiniais testais negalima patikrinti darbuotojo mokymo (NFR 1.3.2.2), rezervacijos kelio ilgio (NFR 1.3.2.3) ir klaidų taisymo tvarkos (NFR 1.3.4.3).

## Darbai ir šio darbo skyriai

Analizės ir projektavimo darbai atitinka šios ataskaitos skyrius; vėlesnių etapų darbai remiasi suprojektuotais sprendimais ir reikalavimais.

| Darbas | Skyrius arba reikalavimas |
|---|---|
| 1.1 Projekto inicijavimas, IS tikslų ir ribų apibrėžimas | 1.1.1, 1.1.2 (su sistemos ribomis) |
| 1.2 Esamos veiklos ir vartotojų poreikių analizė | 1.1.1, 1.1.3; pokalbiai su filialų darbuotojais ir vadovu |
| 1.3 Analogų ir rinkos apžvalga | 1.1.4 |
| 1.4 Funkcinių, nefunkcinių ir perspektyvinių reikalavimų specifikacija | 1.2, 1.3, 1.6 |
| 1.5 Panaudos atvejų, duomenų srautų ir loginio ER modelio sudarymas | 1.4, 1.5.1, 1.5.2 |
| 2.1 Fizinio duomenų modelio ir lentelių projektavimas | 2.1.2, 2.2.2 |
| 2.2 Sistemos struktūros modelio ir funkcijų algoritmų projektavimas | 2.1.1, 2.2.1 |
| 2.3 Vartotojo sąsajos dizainas ir maketai | 2.3.1, 2.3.2 |
| 2.4 Testavimo plano ir testavimo atvejų parengimas | 3.1, 3.2 |
| 2.5 Techninio projekto suderinimas su užsakovu | Visa ataskaita |
| 3.2 Duomenų bazės ir bendrųjų tikrinimo funkcijų kūrimas | 2.2.2 lentelės; 2.2.1 funkcijos `tikrintiUzimtuma` (kviečia PA1, PA2, PA4, PA11, PA22), `tikrintiKlientoTeise` (PA2, PA4, PA9), `skaiciuotiKaina` (PA10); NFR 1.3.3.3 |
| 3.3 Serverio dalies (procesų P1–P7 operacijų) kūrimas | 2.1.1: 16 operacijų, kurias inicijuoja aktorius, ir kitos jų kviečiamos funkcijos; ataskaitos (P7) |
| 3.4 Pastovių žinynų ir duomenų perkėlimo scenarijų parengimas | Vairuotojo pažymėjimo kategorijos, gamintojai, motociklų tipai; perkėlimas iš bendros filialų „Excel“ lentelės (1.1.1), išbandomas su jos kopija: atmetamos eilutės be privalomų kliento duomenų ir sutampančios rezervacijos (`tikrintiUzimtuma`) |
| 3.5 Vartotojo sąsajos kūrimas pagal maketus (LT ir EN kalbos) | 2.3.2 (maketai EKRANAS01–EKRANAS05); NFR 1.3.1.1–NFR 1.3.1.3, NFR 1.3.2.1, NFR 1.3.2.3 |
| 3.6 Prieigos pagal vaidmenis ir duomenų apsaugos realizavimas | NFR 1.3.5.1, NFR 1.3.5.2 |
| 3.7 Aktualių žinynų (modelių, tarifų, baudų pakopų) parengimas | Motociklų modeliai ir jų charakteristikos, tarifai ir baudų pakopos |
| 4.1 Testavimo plano ir atvejų patikslinimas pagal sukurtą sistemą | 3.1, 3.2: testavimo atvejų žingsniai aprašyti per sąsają, todėl patikslinami pagal sukurtą sistemą |
| 4.3 Sistemos testavimas pagal panaudos atvejus ir testavimo atvejus | 3.1.2, TA1–TA4 |
| 4.4, 4.5 Naktiniai testai | Žr. skyrių „Naktiniai testai“ |
| 4.6 Priėmimo bandymai su filialų darbuotojais (UAT) | NFR 1.3.2.2 (naujas darbuotojas po ne ilgesnio kaip 3 val. mokymo dirba savarankiškai); vykdoma su 3.4 scenarijumi perkeltais duomenimis |
| 4.7 Eksploatacinis priėmimo testavimas (OAT) | Pasirengimas eksploatacijai: dubliuojanti duomenų bazė, atsarginės kopijos ir atkūrimas (NFR 1.3.4.1), sintetinė stebėsena (NFR 1.3.3.2), atnaujinimų diegimo tvarka (NFR 1.3.4.3) |
| 4.8 Klaidų taisymas | 4.2–4.7 darbuose rastos klaidos |
| 5.1 Gamybinės infrastruktūros paruošimas | HTTPS (NFR 1.3.5.2), dubliuojanti duomenų bazė ir atsarginės kopijos (NFR 1.3.4.1) |
| 5.2 Įdiegimas ir duomenų perkėlimas (migracija) iš senos sistemos | Paskutinė savaitė prieš paleidimą: sistemos įdiegimas gamybinėje aplinkoje; 3.4 ir 3.7 scenarijais įkeliami žinynai, motociklai, tarifai, klientai ir būsimos rezervacijos iš bendros filialų „Excel“ lentelės (1.1.1), įskaitant įrašytas mokymų metu; po perkėlimo lentelė nebepildoma |
| 5.3 Naudotojo dokumentacijos rengimas | Papildoma vietomis, kurios mokymuose pasirodė sudėtingos |
| 5.4 Darbuotojų mokymai | NFR 1.3.2.2 (ne ilgiau kaip 3 val. vienam darbuotojui) |
| 6.1 Garantinė priežiūra: klaidų taisymas ir atnaujinimai | NFR 1.3.4.3 |
| 6.3 Sintetinė stebėsena ir metinio pasiekiamumo matavimas | NFR 1.3.3.2 |
| 6.4 Atsarginės kopijos ir atkūrimo patikra | NFR 1.3.4.1 |
| 6.5 Projekto užbaigimo ataskaita ir perspektyvinių reikalavimų planas | PR 1.6.1–PR 1.6.4 |

**Ko grafike nėra:** integracijų su išorinėmis sistemomis (pavyzdyje – 3.4). Mokėjimas internetu ir integracija su buhalterinės apskaitos sistema į pirmąją versiją neįeina (sistemos ribos, PR 1.6.1, PR 1.6.3), todėl jų kūrimas planuojamas tik 6.5 darbe.

## Savikontrolė (ataskaitoje nepateikiama)

- Grafikas yra planas tikram užsakovo projektui. Su šiuo kursiniu darbu jis susietas tik techninio projekto suderinimu (2.5): ši savaitė sutampa su darbo gynimu (2026-11-30 – 2026-12-06).
- Lentelė sukurta scenarijumi iš pavyzdžio failo: perimti stiliai ir sąlyginio formatavimo taisyklės, perskaičiuotos jų sritys, metų ir mėnesių antraštės, pertraukos stulpelis. Toliau lentelė taisoma „Excel“ programoje.
- Paveikslas eksportuotas iš „Excel“ į PDF ir paverstas PNG (4 kartus didesne raiška, apkarpytos paraštės). „macOS“ greitoji peržiūra (Quick Look) sąlyginio formatavimo nerodo, todėl juostos joje nematomos.
- Datos PDF faile sutikrintos su apskaičiuotomis: pradžia 2026-09-28, 2.5 – 2026-11-30 – 12-06, UAT 2027-04-05 – 04-25, OAT 2027-04-26 – 05-09, mokymai 2027-05-17 – 05-30, įdiegimas ir migracija 2027-05-31 – 06-06, paleidimas 2027-06-07 – 06-13, pabaiga 2028-06-18, trukmė 90 savaičių (tikrinta 2026-11-29).
- Kategorijų žinynas, kaip ir `10-lenteles.md`, įvedamas diegiant sistemą: scenarijus parengiamas programuojant (3.4), o įkeliamas diegiant (5.2).
- 4.8 trukmė (13 savaičių) įvesta skaičiumi, kad juosta būtų mėlyna; pakeitus 4.6 ar 4.7 trukmę, ją reikia pataisyti ranka, kad 4.8 baigtųsi kartu su 4.7. Tas pats galioja 4.2.
