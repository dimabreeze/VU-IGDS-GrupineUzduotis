# Gynimo scenarijus

Darbo gynimo (2026-12-02) kalbos scenarijus. Pilna versija – apie 23,5 min. be demonstracijos, trumpa – 10 min. (3 skyrius, skaidrės `gynimas/skaidres-4/`). Skaidrės daromos pagal šį scenarijų: eilutė „Ekrane“ nusako tik tai, ką žiūrovas mato, o ne skaidrės dizainą. Būsena: antras variantas (po Dmitrij pastabų), 2026-11-30.

Sumanymas. Gynimas vyksta kaip užsakovo techninio projekto suderinimo posėdis. Sistema ekrane auga: duomenų srautų diagrama pradedama nuo mažiausios sistemos ir pildoma po kiekvieno scenarijaus. Skaidrėms naudojamos esamų diagramų kopijos, kuriose nereikalingi elementai pašalinti arba pritemdyti. Pradinė drobė vadinama „mažiausia sistema“: pirmojo diagramos varianto saugykloje nėra, yra tik pirmos dienos sąrašas „neįeina“ (`projektas/sprendimai.md`, 2026-11-18).

A – Antanas, B – Dmitrij (6 bloke – jo asmeninis pavyzdys); 1, 8 ir 14 blokams reikia abiejų balsų.

Sistemos atsakymai kabutėse paimti iš ataskaitos ir iš `make local-tikrinti` išvesties (paleista 2026-11-30: 16 taisyklių be pažeidimų, 24 ir 12 atvejų sutampa, apie 8 s).

## 1. Arka

Pradedame nuo Ganto diagramos: pagal užsakovo grafiką šią savaitę derinamas techninis projektas, todėl gynimas vyksta kaip tas posėdis. Parodome užsakovo šiandieną (du kanalai, viena lentelė) ir rinką, kurioje grąžinimo į kitą filialą nesiūlo niekas. Braižome mažiausią sistemą, kuri pakeistų „Excel“ lentelę, o šalia – sąrašą „neįeina“ su tuo pačiu grąžinimu. Posūkis: eilutę grąžiname, ir sistema ima augti – penki scenarijai, kiekvienas prideda blokų diagramoje ir kainuoja mums klaidą, atsisakytą sprendimą arba sąmoningą auką. Kulminacija – penktas scenarijus: pradžios scena pakartojama su sistema, be užrakto įrašomos abi rezervacijos, su užraktu – viena. Tada visas vaizdas, patikra bandomąja duomenų baze ir tai, kas bus po parašo. Pabaigoje išeiname iš vaidmens: tikros aštuonios darbo dienos, 106 sprendimai, Claude Code, prisipažinimas dėl apimties – ir prašome projektą patvirtinti.

## 2. Scenarijus (apie 23,5 min. be demonstracijos)

### 0. Kvietimas į posėdį – 0:45 – A

**Tikslas.** Nustatyti rėmą ir atskirti kalendorius.

**A:** Laba diena. Mes – Dmitrij Kosmakov ir Antanas Čypas.

Pradėsime nuo grafiko. Tai motociklų nuomos įmonės UAB „Brrrūm“ informacinės sistemos kūrimo planas: 90 savaičių, šeši etapai. Analizė baigta. Projektavimas baigiasi techninio projekto suderinimu su užsakovu, ir tam skirta savaitė – nuo 2026-11-30 iki 2026-12-06. Tai ši savaitė.

Todėl ataskaitos neperpasakosime. Surengsime tą posėdį. Jūs – užsakovas. Mes parodysime, ką suprojektavome, kodėl būtent taip ir ką teko keisti. Pabaigoje paprašysime projektą patvirtinti.

Viena pastaba: grafike – užsakovo projekto datos. Kada ir kaip dirbome mes patys, pasakysime pabaigoje.

**Ekrane.** Ganto diagrama (1.1.5), pažymėta savaitė 2026-11-30 – 2026-12-06, užrašas „Jūs esate čia“.

**Perėjimas.** „Pradėkime nuo to, kaip jūsų įmonė dirba šiandien.“

### 1. Jūsų šiandiena – 1:30 – A ir B

**Tikslas.** Pagrindinę problemą parodyti scena, prie kurios grįšime kulminacijoje.

**A:** Skambutis į filialą. Klientas klausia, ar kitą savaitgalį laisvas „Hornet“. Atsidarau lentelę. Laisvas. Įrašau.

**B:** Tą pačią minutę – žinutė per „Facebook“. Kitas klientas, tas pats savaitgalis, tas pats „Hornet“. Atsidarau tą pačią lentelę. Laisvas. Įrašau.

**A:** Nė vienas iš mūsų nesuklydo. Lentelėje jis tikrai buvo laisvas.

**B:** O savaitgalį prie vieno motociklo ateis du klientai.

**A:** Taip šiandien dirba „Brrrūm“. Trys filialai – Vilniuje, Kaune ir Klaipėdoje. Apie 40 motociklų, 15 modelių, sezonas nuo balandžio iki spalio. Rezervacijos priimamos telefonu, el. paštu ir „Facebook“ žinutėmis, o laisvi motociklai tikrinami vienoje „Excel“ lentelėje, kurią pildo visi trys filialai.

**B:** Ataskaitoje surašėme aštuonias problemas. Įsidėmėkite keturias – prie kiekvienos šiandien grįšime. Dvigubos rezervacijos. Motociklą būtina grąžinti ten, kur jis paimtas. Vairuotojo pažymėjimo kategorija patikrinama ne visada. Kaina ir bauda skaičiuojamos ranka.

**Ekrane.** Viena lentelės eilutė, į kurią iš dviejų pusių įrašomos dvi rezervacijos, po ja – du klientai (tie patys bus 8 bloke); tada aštuonios problemos, keturios paryškintos.

**Perėjimas.** „Prieš projektuodami pažiūrėjome, kaip dirba kiti.“

### 2. Ką daro rinka – 1:15 – B

**Tikslas.** Parodyti analogų analizę ir įsiminti eilutę, kuri pakeis projektą.

**B:** Peržiūrėjome aštuonių Lietuvos motociklų nuomos įmonių svetaines. Keturis analogus ataskaitoje aprašėme išsamiai: Bikerent, KuBa Motors, RideRent ir paruoštą SaaS sistemą RentSyst.

Paieška pagal datas yra tik keliose svetainėse. KuBa Motors rezervaciją tvirtina darbuotojas: klientas užpildo formą ir laukia atsakymo. Ar kas nors tikrina pažymėjimo kategoriją, viešai nematyti niekur. Lentelėje ten klaustukai. Klaustukas reiškia „viešai nėra informacijos“ – faktų nesugalvojome.

O dabar viena eilutė: grąžinimas į kitą filialą. Bikerent taisyklėse parašyta tiesiai: motociklą galima grąžinti tik toje pačioje vietoje. KuBa Motors grąžinimo vietą derina individualiai. Kaip įprastos paslaugos jo nesiūlo nė viena nagrinėta Lietuvos įmonė.

Įsiminkite šią eilutę. Po minutės prie jos grįšime.

**Ekrane.** Analogų palyginimo lentelė (1.1.4), paryškinta eilutė „Grąžinimas į kitą filialą“.

**Perėjimas.** „Dabar – ką siūlome mes.“

### 3. Mažiausia sistema – 1:15 – A

**Tikslas.** Duoti augimo atskaitos tašką ir parodyti išbrauktą eilutę.

**A:** Pradėkime nuo mažiausios sistemos, kuri pakeistų lentelę.

Jai reikia nedaug. Klientas pats susiranda laisvą motociklą ir jį rezervuoja. Filialo darbuotojas motociklą išduoda ir priima atgal. Visi žiūri į vieną duomenų bazę, todėl atsakymas „laisvas“ visiems tas pats.

Ekrane – mūsų duomenų srautų diagrama, tik kol kas maža jos dalis: du vartotojai, trys procesai, penkios saugyklos. Per kitas dešimt minučių ji išaugs iki trijų vartotojų, septynių procesų ir aštuonių saugyklų. Kiekvieną naują bloką pridėsime tik parodę, kam jo reikia.

Šalia – sąrašas, kurį surašėme pirmą darbo dieną: kas į pirmąją versiją neįeina. Mokėjimas internetu. Išsamus pažeidimų registravimas. Mobilioji programėlė. Ir grąžinimas į kitą filialą. Jis atrodė per sudėtingas pirmai versijai.

**Ekrane.** Duomenų srautų diagrama, kurioje palikti tik E1, E2, P1, P2, P3 ir DS1–DS5; šalia – keturių eilučių sąrašas „Į pirmąją versiją neįeina“.

**Perėjimas.** „O dabar – prie eilutės, kurią prašėme įsiminti.“

### 4. „Paimti Vilniuje, grąžinti Klaipėdoje“ – 3:15 – B, tada A

**Tikslas.** Pagrindinis posūkis: eilutė grįžta, atsiranda buvimo vietos taisyklė, matyti vienos reikalavimų eilutės kaina.

**B:** Rinkos apžvalga parodė: grąžinimo į kitą filialą nesiūlo niekas. O „Brrrūm“ turi tris filialus trijuose miestuose. Klientui, kuris važiuoja iš Vilniaus į Klaipėdą, nebereikėtų grįžti atgal. Tą pačią dieną šią eilutę iš sąrašo „neįeina“ perkėlėme į sistemos ribas.

Ir netrukus supratome, kodėl ji atrodė sudėtinga.

Susipažinkite: Honda CB500 Hornet, valstybinis numeris 52 UVE. Tai pavyzdys iš mūsų bandomųjų duomenų, šiandien jį dar matysite. Motociklas stovi Vilniuje. Klientas jį rezervavo nuo 2027-05-12 iki 2027-05-15: paimti Vilniuje, grąžinti Klaipėdoje.

Kitas klientas nori to paties motociklo savaite anksčiau: paimti 2027-05-05 Vilniuje, grąžinti 2027-05-08 Kaune. Datos nesutampa. Ar motociklas laisvas?

Ne. Gegužės dvyliktą, dešimtą ryto, jis turi stovėti Vilniuje, o stovėtų Kaune. Sistema atsako: „Motociklą reikia grąžinti į filialą Vilnius, nes 2027-05-12 10:00 ten prasideda kita jo nuoma“. Jei klientas pasirenka grąžinimą į Vilnių – motociklas laisvas.

Taip atsirado motociklo buvimo vietos taisyklė. Naują laikotarpį galima įrašyti, kai tenkinamos trys sąlygos. Jis nesutampa su kitais to motociklo laikotarpiais. Jo pradžioje motociklas bus tame filiale, kuriame laikotarpis prasideda. Jo pabaigoje motociklas bus ten, kur prasideda kitas jo laikotarpis.

**A:** O dabar – kiek kainavo viena eilutė reikalavimuose. Žiūrėkite į diagramą.

Nuoma dabar turi du filialus: išdavimo ir grąžinimo.

Jei motociklai grąžinami kitur, viename filiale jų susikaupia per daug. Juos reikia parvežti. Atsiranda nauja esybė – Perkėlimas, naujas panaudos atvejis PA22, naujas procesas P6 ir nauja saugykla DS7. Perkėlimus planuoja administratorius – diagramoje atsiranda trečias vartotojas.

Kad administratorius žinotų, ką ir kur vežti, jam reikia ataskaitos: kiek motociklų kiekviename filiale padaugėjo ir kiek sumažėjo. Tai procesas P7.

Buvo ir kompromisas. Grąžinimo filialas pasirenkamas rezervuojant, o ne grąžinant. Jei klientas persigalvoja, rezervacija keičiama, ir sistema taisyklę patikrina dar kartą. Kitaip ji nežinotų, kur motociklas bus rytoj.

Šią taisyklę tikrina testavimo atvejis TA1 – būtent su 52 UVE.

**Ekrane.** Scenarijaus viršelis su piešiniu; 52 UVE laiko juosta, tada ta pati juosta su trimis taisyklės sąlygomis; tada duomenų srautų diagrama, kurioje atsiranda E3, P6, DS7 ir P7; ER fragmentas: Nuoma su dviem ryšiais į Filialą, Perkėlimas.

**Perėjimas.** „Motociklas būna užimtas ne tik tada, kai juo kas nors važiuoja.“

### 5. „Motociklas servise“ – 1:30 – A

**Tikslas.** Trys laikotarpių rūšys ir klaida duomenų srautų diagramoje.

**A:** Motociklams reikia techninės priežiūros. Lengviausia būtų pažymėti būseną „remontuojamas“. Bet būsena nepasako, nuo kada ir iki kada. Todėl techninė priežiūra pas mus – laikotarpis su pradžia ir pabaiga. Diagramoje atsiranda procesas P4 ir saugykla DS6.

Dabar turime tris laikotarpių rūšis: nuomą, techninę priežiūrą ir perkėlimą. Visoms taikomas tas pats užimtumo tikrinimas.

Pirmas planas buvo kitoks. Pirmame diagramos plane kiekvienas procesas pats skaitė nuomų, priežiūros ir perkėlimų saugyklas. Beveik visi srautai susikirto, diagrama tapo neįskaitoma. Ir tai buvo ne tik vaizdinis triukšmas. Pajutome, kad atsakomybė už užimtumo tikrinimą pasklido po visą sistemą ir mes prarandame procesų kontrolę.

Persigrupavome ir užimtumo tikrinimą patikėjome vienam procesui – P1. Rezervacija, priežiūra ir perkėlimas siunčia jam motociklą ir laikotarpį ir gauna atsakymą. Taisyklė aprašyta vienoje vietoje, o ne keturiose, – ir vienoje funkcijoje, `tikrintiUzimtuma`.

Pasaulyje, kuriame visi pamišę dėl mikroservisų, mus išgelbėjo vienas makroservisas.

**Ekrane.** Scenarijaus viršelis su piešiniu; duomenų srautų diagrama: atsiranda P4 ir DS6; paryškintos rodyklės iš P2, P4, P6 į P1 ir srautai iš DS5, DS6, DS7 į P1.

**Perėjimas.** „Kol kas tikrinome tik motociklą. Dabar – klientą.“

### 6. „Pažymėjimas baigiasi kelionės viduryje“ – 3:00 – B

**Tikslas.** Kliento teisės tikrinimas, atsisakytas sprendimas dėl kategorijų apimties ir vienas pakeitimas, perėjęs per visus modelius.

**B:** BMW F 900 R. Jam vairuoti reikia A kategorijos. Klientas ją turi ir nori motociklo nuo 2027-05-09 iki 2027-05-12.

Rezervacijos dieną viskas tvarkoje. Bet jo A kategorija galioja iki 2027-05-10. Paskutines dvi dienas jis važiuotų be galiojančios kategorijos.

Taip nutinka. Kartą pats nepastebėjau, kad mano pažymėjimas nebegalioja, – susigriebiau tik beveik po pusantro mėnesio. Norime, kad jūsų klientai pinigus leistų motociklų nuomai, o ne baudoms.

Todėl tikriname visą nuomos laikotarpį, o ne rezervacijos dieną. Sistema atsako: „A kategorija galioja iki 2027-05-10, o nuoma baigiasi 2027-05-12“. Ekrane klientas mato būtent šį sakinį, su abiem datomis. Tai nefunkcinis reikalavimas NFR 1.3.2.4, ir jis galioja visiems atsisakymams, kuriuos šiandien girdite.

Duomenų modelyje tam reikėjo vieno sprendimo: galiojimo datą saugome kiekvienai kategorijai atskirai.

Vieno sprendimo čia atsisakėme. Iš pradžių sistema pati žinojo, kad A kategorija apima A2, A1 ir AM. Bet ką leidžia kategorija, nustato teisės aktai: jie keičiasi ir skirtingose šalyse gali skirtis. Sistema jų nedubliuoja. Ji tikrina viena: ar pažymėjime yra būtent ta kategorija, kurios reikia modeliui. Taip dalį atsakomybės perdavėme klientui: registruodamas pažymėjimą, jis pažymi visas kategorijas, kurias šis suteikia. Klientas, turintis A, bet nepažymėjęs A2, gaus atsisakymą. Kaina maža – viena užuomina formoje.

Ir vėlesnis posūkis – po recenzijos. Pažymėjimo duomenis rezervuodamas įveda pats klientas, o dokumentą darbuotojas pamato tik filiale. Todėl dabar pažymėjimas tikrinamas du kartus: rezervuojant ir išduodant. Darbuotojas sutikrina dokumentą, prireikus pataiso duomenis, ir funkcija `tikrintiKlientoTeise` tikrina dar kartą.

Taip, atrodytų, ką tik atsakomybę perdavėme klientui – ir iš karto pridėjome rankinio darbo darbuotojui. Deja, galutinė kontrolė turi likti filiale, ir be šio papildomo žingsnio neapsieisime.

Šis vienas pakeitimas perėjo per visą projektą. Reikalavimas FR 1.2.3. Panaudos atvejų diagrama: PA9 įtraukia PA7. Duomenų srautų diagrama: naujas srautas iš P3 į DS4. Struktūrinė schema. Išdavimo formos aprašymas. Naujas TA2 žingsnis. Tokį pakeitimą galima atsekti, nes visur tie patys numeriai.

**Ekrane.** Scenarijaus viršelis su piešiniu; ER fragmentas: Klientas – „turi teisę“ („Galioja iki“) – Kategorija – „reikalauja“ – Motociklo modelis; EKRANAS02 su atsisakymu; tada duomenų srautų diagrama su paryškintu srautu P3 → DS4.

**Perėjimas.** „Lieka tai, ko iš anksto patikrinti neįmanoma.“

### 7. „Grąžino trimis valandomis vėliau“ – 2:30 – A

**Tikslas.** Kaina ir bauda, kontrolinio taško radinys, ribos to, ką sprendžia funkcija.

**A:** BMW G 310 R, Vilnius. Klientas turėjo jį grąžinti 10:00. Grąžino 13:00. O 11:00 to paties motociklo jau laukė kitas klientas.

Pirma – pinigai. Pavėlavęs klientas moka baudą pagal pakopas: nuo vienos valandos – 10 €, nuo trijų – 25 €, nuo paros – 60 €. Pakopos nesumuojamos. Trys valandos – 25 €. Dvi paros po 60 € ir bauda: 145 €. Skaičiuoja funkcija `skaiciuotiKaina`, o ne darbuotojas.

Čia, sutikrindami modelius tarpusavyje, radome spragą. Baudų pakopas klientas mato rezervacijos patvirtinime. Bet jei per tą laiką tarifas pasikeistų, grąžinant bauda būtų skaičiuojama pagal kitas pakopas, nei jis matė. Todėl nuomą susiejome su tarifu, galiojusiu rezervacijos dieną. O tarifo, pagal kurį jau yra rezervacijų, keisti negalima: jis uždaromas data ir kuriamas naujas. Tarifus, parką ir darbuotojų paskyras tvarko administratorius – diagramoje atsiranda procesas P5 ir paskutinė saugykla DS8.

Antra – laukiantis klientas. Čia funkcija nepadės: vėlavimo iš anksto žinoti negalima. Tai sprendžia procesas. Motociklo išduoti negalima, kol ankstesnė nuoma negrąžinta. Darbuotojo tvarkaraštyje vėluojanti nuoma pažymėta, šalia – kas laukia. Darbuotojas gali perkelti rezervaciją į kitą motociklą, ją atšaukti arba, jei klientas sutinka palaukti, pakeisti nuomos pradžią. Mūsų pavyzdyje klientas palaukė, motociklą gavo 13:20 ir vietoj dviejų parų sumokėjo už vieną.

Ko nepadarėme. Svarstėme privalomą tarpą tarp nuomų ir jį atmetėme: ilgų vėlavimų jis neišsprendžia, o parko prieinamumą mažina. Kompensacijos laukusiam klientui pirmoje versijoje nėra – tai perspektyvinis reikalavimas PR 1.6.4. Ir vienas sąmoningas nukrypimas nuo normalizacijos: galutinę kainą ir baudą saugome, nors jas galima apskaičiuoti. Tai užfiksuotas atsiskaitymas: taisyklės gali keistis, sumokėta suma – ne.

**Ekrane.** Scenarijaus viršelis su piešiniais (vėluojantis ir laukiantis); EKRANAS04 su žyma „Vėluoja 3 val.“; pavėluoto grąžinimo iliustracija (2.2.1); ER fragmentas: Tarifas – „įkainojama“ – Nuoma, Baudos pakopa; duomenų srautų diagrama, kurioje atsiranda P5 ir DS8.

**Perėjimas.** „Liko paskutinis scenarijus. Jūs jį jau matėte – pačioje pradžioje.“

### 8. „Du klientai tą pačią sekundę“ – 2:15 (su demonstracija +1:00) – A ir B

**Tikslas.** Kulminacija: 1 bloko scena pakartojama su sistema.

**B:** Prisimenate skambutį ir žinutę? Du klientai, vienas motociklas, ta pati minutė. Tik dabar vietoj lentelės – mūsų sistema.

**A:** Atrodytų, problema jau išspręsta. Duomenų bazė viena. Yra funkcija, kuri tikrina užimtumą. Antrasis klientas gaus atsakymą „užimtas“.

**B:** Negaus. Jei abu paspaudžia „Patvirtinti rezervaciją“ tą pačią akimirką, abu patikrinimai įvyksta anksčiau, nei kuris nors spėja įrašyti. Abu mato: laisvas. Abu įrašo. Tas pats, kas su lentele, tik greičiau.

**A:** Diagramoje to nepamatysi. Tai parodė bandomoji duomenų bazė: dvi rezervacijos tam pačiam 52 UVE, tas pats laikotarpis, vienu metu.

*(Demonstracija: `make db-lygiagreti`. Išvestis komentuojama dviem dalimis: pirma „Be užrakto“, tada „Su užraktu“. Be demonstracijos ta pati išvestis rodoma skaidrėje.)*

**A:** Be užrakto įrašytos abi. Du rezervacijų numeriai vienam motociklui.

**B:** Sprendimas – užraktas. Funkcija tik tikrina. Transakciją valdo operacija: užrakina motociklo įrašą, tikrina, įrašo ir tik tada užraktą nuima. Antroji rezervacija palaukia, tikrina iš naujo ir jau mato pirmąją.

**A:** Su užraktu pirmam klientui – rezervacijos numeris. Antram – „Motociklas užimtas 2027-05-05 10:00 – 2027-05-08 10:00 (nuoma)“. Tai reikalavimas NFR 1.3.3.3 ir testavimo atvejis TA4. Jis vykdomas automatizuotai: ranka tos pačios akimirkos nepagausi.

**B:** Pažiūrėkite į diagramą. Joje nieko naujo neatsirado. Užraktas nėra duomenų srautas, todėl duomenų srautų diagramoje jo nėra. Jis aprašytas 2.2.1 skyriuje, penkiais operacijos žingsniais.

**Ekrane.** Scenarijaus viršelis su tais pačiais dviem klientais kaip 1 bloke; ta pati lentelės scena, tik sistemoje; dviejų vienu metu pateiktų rezervacijų iliustracija (2.2.1) arba terminalas; šalia – nepasikeitusi duomenų srautų diagrama.

**Perėjimas.** „Sistema augo penkis kartus. Bet projektas – tai ir tai, ką iš jo išėmėme.“

### 9. Ką išėmėme – 0:50 – B

**Tikslas.** Sąmoningos aukos ir pirmosios versijos ribos.

**B:** Kelis dalykus išėmėme sąmoningai.

Nesėkmingų prisijungimų žurnalą ir paskyros blokavimą. Prisijungimą laikome bazine funkcija ir jo neprojektuojame. Vadinasi, diagramoje nebūtų proceso, kuris tą žurnalą pildytų. Loginėje ER diagramoje – viena esybe mažiau.

Mokėjimo faktą. Sistema apskaičiuoja kainą, baudą ir užstatą, bet pirmoje versijoje mokama filiale. Mokėjimas internetu – perspektyvinis reikalavimas PR 1.6.1.

Ir mobiliąją programėlę: sąsaja veikia nuo 360 pikselių pločio, todėl telefone klientas rezervuoja naršyklėje.

Iš viso antros versijos laukia keturi perspektyviniai reikalavimai: PR 1.6.1–PR 1.6.4.

**Ekrane.** ER fragmentas su Paskyra ir perbrauktu bloku „Prisijungimo bandymas“; sąrašas PR 1.6.1–PR 1.6.4.

**Perėjimas.** „O dabar – visa sistema iš karto.“

### 10. Visas vaizdas – 1:30 – A

**Tikslas.** Sudėti visą vaizdą ir parodyti atsekamumą.

**A:** Štai visa duomenų srautų diagrama. Trys vartotojai, septyni procesai, aštuonios saugyklos, penkiasdešimt srautų. Ataskaitoje ji vos telpa į puslapį. Bet jūs ką tik matėte, iš kur atsirado kiekvienas jos blokas.

Tas pats ir kituose modeliuose. Penki funkciniai ir keturiolika nefunkcinių reikalavimų. 22 panaudos atvejai. 16 esybių loginėje ER diagramoje, iš jų – 18 lentelių. Dvi papildomos atsirado iš ryšių „daug su daug“, ir abu juos šiandien matėte: kliento kategorijos ir perkeliami motociklai. Trys išsamiai aprašytos funkcijos – toms taisyklėms, kurių duomenų bazės apribojimai neužtikrina. Penki ekranai, nuo 360 pikselių pločio. Keturi testavimo atvejai, ir jie dengia visus penkis šiandienos scenarijus.

Visa tai sieja atsekamumo matrica, 1 priedas. Paimkime vieną eilutę – PA9, „Įforminti išdavimą“. Reikalavimas FR 1.2.3. Procesas P3. Saugyklos DS2, DS4 ir DS5. Kviečia pažymėjimo tikrinimą PA7 ir ridos fiksavimą PA12. Tikrina TA2 šeštas žingsnis ir TA3. Taip skaitoma kiekviena iš 22 eilučių.

**Ekrane.** Visa duomenų srautų diagrama be pritemdymų; tada skaičiai; tada matricos eilutė PA9 (1 priedas).

**Perėjimas.** „Lieka klausimas: iš kur žinome, kad tai veikia?“

### 11. Kaip patikrinome – 1:15 (su demonstracija +2:30) – B

**Tikslas.** Projekto patikra veikiančia duomenų baze; iš anksto atsakyti į klausimą „ar jūs vis dėlto programavote?“.

**B:** Sistema dar nesukurta – tai projektas. Bet diagramą galima patikrinti tik akimis, o mes norėjome daugiau. Todėl pagal fizinį modelį sukūrėme bandomąją duomenų bazę: 18 lentelių, išgalvoti duomenys, trys funkcijos. Į ataskaitą ji neįeina – tai mūsų savikontrolė.

Viena komanda, aštuonios sekundės.

*(Demonstracija: `make local-tikrinti`. Išplėstinis variantas: trys funkcijų kvietimai iš skaidrės „Demonstracija“ pastabų.)*

16 duomenų taisyklių – nė vieno pažeidimo. 24 funkcijų atvejai – visi sutampa su laukiamais. 12 ataskaitų atvejų – visi sutampa. Iš dviejų vienu metu pateiktų rezervacijų patvirtinta viena.

Atsakymai kabutėse, kuriuos šiandien girdėjote, – ne mūsų sugalvoti sakiniai. Juos grąžino šios funkcijos. Iš tos pačios duomenų bazės paimti testavimo atvejų duomenys, maketų duomenys ir 2 priedo ataskaitų pavyzdžiai.

Svarbu: tai ne realizacija. Ataskaitoje duomenų bazių valdymo sistema nepasirinkta, naudojami tik SQL standarto tipai. Bandomoji duomenų bazė atsako į vieną klausimą: ar tai, ką nubraižėme, veikia.

**Ekrane.** Terminalas arba trys eilutės „Gerai: …“ ir dviejų rezervacijų rezultatas.

**Perėjimas.** „Grįžkime prie grafiko.“

### 12. Kas bus po parašo – 1:00 – A

**Tikslas.** Terminai ir sprendimas dėl staigaus perėjimo.

**A:** Jei techninį projektą patvirtinsite, 2026-12-07 prasideda programavimas – devynios savaitės. Tada testavimas – keturiolika savaičių, su priėmimo bandymais jūsų filialuose. Diegimas – penkios. Sistemą paleidžiame 2027-06-07 savaitę.

Vienas sprendimas jums gali nepatikti: perėjimas staigus. Nuo paleidimo dienos rezervacijos priimamos tik sistemoje, lentelė nebepildoma. Lygiagretaus darbo atsisakėme sąmoningai: dvi rezervacijų vietos – tai vėl dvigubos rezervacijos. Būtent tai, nuo ko šiandien pradėjome.

Riziką mažina trys dalykai. Duomenų perkėlimas iš anksto išbandomas su lentelės kopija. Priėmimo bandymai vyksta jau su perkeltais duomenimis. O po paleidimo – metai garantinės priežiūros.

**Ekrane.** Ganto diagrama, paryškinta dalis po „Jūs esate čia“ ir paleidimo savaitė.

**Perėjimas.** „Čia posėdis baigiasi.“

### 13. Kaip tai darėme iš tikrųjų – 1:20 – B, tada A

**Tikslas.** Išeiti iš vaidmens: kaip dirbome iš tikrųjų, apimtis, dirbtinis intelektas.

**B:** Trumpam grįžtame į auditoriją. „Brrrūm“ – išgalvota įmonė. O tai, kaip sistema augo, – ne.

Darbą pradėjome lapkričio viduryje. Iš pradžių planavome remtis tuo, ką jau turėjome, – laboratorinio darbo ER diagramomis, logine ir fizine. Bet labai greitai grįžome į įprastą kūrimo ciklo ratą: analizė, projektavimas, patikra, pastabos – ir GOTO 1.

Aštuonios darbo dienos. 57 pakeitimų įrašai saugykloje. 106 sprendimai žurnale, kiekvienas su data ir priežastimi. Viskas, ką šiandien pavadinome klaida ar posūkiu, ten užrašyta.

**A:** Dirbome su Claude Code: jis tikrino nuoseklumą, kalbą ir recenzavo; sprendimus priėmėme mes.

Ir vienas prisipažinimas, tas pats, kurį parašėme lydraštyje. Į užduoties rėmus netilpome. Kai darbas įdomus, sunku sustoti per vidurį, o tą vidurį rasti kartais dar sunkiau.

**Ekrane.** Mūsų tikrų datų juosta 2026-11-18 – 2026-11-29 su užrašu „Mūsų darbas“; trys skaičiai: 8, 57, 106.

**Perėjimas.** „Ir paskutinis sakinys – vėl posėdyje.“

### 14. Prašome tvirtinti – 0:20 – A ir B

**Tikslas.** Uždaryti rėmą ir pradėti klausimus.

**A:** Šiandien matėte brėžinį – motociklo dar nėra. Bet kiekviena šio brėžinio linija turi priežastį, numerį ir testą.

**B:** Techninis projektas paruoštas. Prašome tvirtinti – ir klausti.

**Ekrane.** Ganto diagrama su „Jūs esate čia“ arba trys filialai su 52 UVE maršrutu.

## 3. 10 minučių versija

Pranešimui skiriama 10 min. (be klausimų). Skaidrės – `gynimas/skaidres-4/` (18 pagrindinių skaidrių ir atsarginės). Apie 800 žodžių, apie 8,5 min.; likusi minutė – pauzėms. Tekstas paimtas iš pilnos versijos; 9 blokas išimtas, 11 įlietas į 8, 12 – į 14; 5–7 blokai – po sakinį ar du kiekvienam sprendimui, o duomenų srautų diagrama auga paspaudimais kartu su sakiniais.

### 0. Kvietimas – 0:30 – A

**A:** Laba diena. Mes – Dmitrij Kosmakov ir Antanas Čypas. Tai UAB „Brrrūm“ informacinės sistemos kūrimo grafikas: 90 savaičių, šeši etapai. Analizė baigta, o ši savaitė skirta techninio projekto suderinimui su užsakovu. Todėl ataskaitos neperpasakosime. Surengsime tą posėdį. Jūs – užsakovas. Parodysime, ką suprojektavome ir kodėl būtent taip, o pabaigoje paprašysime projektą patvirtinti.

### 1. Jūsų šiandiena – 1:20 – A ir B

**A:** Skambutis į filialą. Klientas klausia, ar kitą savaitgalį laisvas „Hornet“. Atsidarau lentelę. Laisvas. Įrašau.

**B:** Tą pačią minutę – žinutė per „Facebook“. Kitas klientas, tas pats „Hornet“. Atsidarau tą pačią lentelę. Laisvas. Įrašau.

**A:** Nė vienas iš mūsų nesuklydo. O savaitgalį prie vieno motociklo ateis du klientai.

**B:** Taip šiandien dirba „Brrrūm“: trys filialai, apie 40 motociklų, sezonas nuo balandžio iki spalio. Rezervacijos – telefonu, el. paštu ir „Facebook“, o viskas – vienoje „Excel“ lentelėje.

Ataskaitoje surašėme aštuonias problemas. Dvigubos rezervacijos. Nėra momentinio patvirtinimo – klientas laukia darbuotojo atsakymo. Sezono metu darbuotojai skendi skambučiuose ir žinutėse. Klientas nemato pasiūlymo ir negali pats rasti motociklo. Kaina ir bauda skaičiuojamos ranka. Pažymėjimo kategorija tikrinama ne visada. Motociklą galima grąžinti tik ten, kur jis paimtas. O vadovas neturi apžvalgos: užimtumą tenka skaičiuoti iš lentelės. Prie keturių šiandien grįšime: dvigubos rezervacijos, kaina ir bauda, kategorija ir grąžinimas į kitą filialą.

**Ekrane.** Lentelės scena su dviem klientais; tada aštuonios problemos, paspaudus paryškėja keturios.

### 2. Rinka – 0:20 – B

**B:** Peržiūrėjome aštuonių Lietuvos nuomos įmonių svetaines, keturias aprašėme išsamiai. Grąžinimo į kitą filialą kaip įprastos paslaugos nesiūlo nė viena. Įsiminkite šią eilutę.

### 3. Mažiausia sistema – 0:35 – A

**A:** Pradedame nuo mažiausios sistemos, kuri pakeistų lentelę. Klientas pats susiranda laisvą motociklą ir jį rezervuoja, darbuotojas išduoda ir priima. Visi žiūri į vieną duomenų bazę. Diagramoje – du vartotojai, trys procesai, penkios saugyklos. Šalia – pirmos dienos sąrašas „neįeina“, ir jame – grąžinimas į kitą filialą: jis atrodė per sudėtingas.

### 4. „Paimti Vilniuje, grąžinti Klaipėdoje“ – 2:00 – B, tada A

**B:** Bet „Brrrūm“ turi tris filialus trijuose miestuose, o rinkoje šios paslaugos nesiūlo niekas. Tą pačią dieną eilutę grąžinome į sistemos ribas – ir netrukus supratome, kodėl ji atrodė sudėtinga.

Honda CB500 Hornet, 52 UVE, iš mūsų bandomųjų duomenų. Rezervuotas nuo 2027-05-12 iki 2027-05-15: paimti Vilniuje, grąžinti Klaipėdoje. Kitas klientas nori jo savaite anksčiau: 2027-05-05 – 2027-05-08, grąžinti Kaune. Datos nesutampa. Ar motociklas laisvas?

Ne. Gegužės dvyliktą, dešimtą ryto, jis turi stovėti Vilniuje. Sistema atsako: „Motociklą reikia grąžinti į filialą Vilnius, nes 2027-05-12 10:00 ten prasideda kita jo nuoma“. Grąžinus į Vilnių – laisvas.

Taip atsirado buvimo vietos taisyklė: naujas laikotarpis nesutampa su kitais, prasideda ten, kur motociklas tuo metu bus, ir baigiasi ten, kur prasideda kitas.

**A:** Viena eilutė reikalavimuose kainavo nemažai. Motociklai susikaupia viename filiale – juos reikia parvežti. Atsiranda Perkėlimas: procesas P6, saugykla DS7 ir trečias vartotojas – administratorius. O kad jis žinotų, ką vežti, – filialų balanso ataskaita, procesas P7. Taisyklę tikrina testavimo atvejis TA1 – su tuo pačiu 52 UVE.

### 5–7. Dar trys scenarijai – 1:00 – A

**A:** Sistema augo dar tris kartus. Techninė priežiūra tapo laikotarpiu, o ne būsena. Pirmas planas buvo kitoks: kiekvienas procesas pats tikrino užimtumą, ir srautai susikirto. Užimtumo tikrinimą patikėjome vienam procesui, P1, ir vienai funkcijai. Pasaulyje, kuriame visi pamišę dėl mikroservisų, mus išgelbėjo vienas makroservisas. Pažymėjimo kategorija turi galioti visą nuomos laikotarpį ir tikrinama du kartus: rezervuojant ir išduodant. Kaina ir bauda skaičiuojamos pagal tarifą, galiojusį rezervacijos dieną. Diagrama pilna: trys vartotojai, septyni procesai, aštuonios saugyklos.

**Ekrane.** Duomenų srautų diagrama auga keturiais paspaudimais: P4 ir DS6; srautai į P1 ir kairiame viršutiniame kampe – schema „Pirmas planas → persigrupavus“; P3 → DS4 (schema dingsta); P5 ir DS8.

### 8 ir 11. „Du klientai tą pačią sekundę“ – 1:50 – B ir A

**B:** Liko paskutinis scenarijus. Jūs jį jau matėte – pačioje pradžioje. Du klientai, vienas motociklas, ta pati sekundė. Tik dabar vietoj lentelės – mūsų sistema.

**A:** Atrodytų, problema išspręsta: duomenų bazė viena, funkcija tikrina užimtumą.

**B:** Ne. Jei abu paspaudžia „Patvirtinti“ tą pačią akimirką, abu patikrinimai įvyksta anksčiau, nei kuris nors įrašo. Abu mato: laisvas. Tas pats, kas su lentele, tik greičiau.

**A:** Tai parodė bandomoji duomenų bazė, kurią sukūrėme pagal fizinį modelį. Be užrakto įrašytos abi rezervacijos. Su užraktu pirmam klientui – rezervacijos numeris, antram – „Motociklas užimtas 2027-05-05 10:00 – 2027-05-08 10:00 (nuoma)“. Tai NFR 1.3.3.3 ir TA4.

**B:** Užraktas nėra duomenų srautas, todėl diagramoje nieko naujo. Ta pati duomenų bazė patikrino visą projektą: 16 taisyklių be pažeidimų, 24 funkcijų ir 12 ataskaitų atvejų sutampa. Tai ne realizacija – tik patikra, ar tai, ką nubraižėme, veikia.

### 10. Visas vaizdas – 0:45 – A

**A:** Štai visa diagrama, penkiasdešimt srautų, ir jūs matėte, iš kur atsirado kiekvienas blokas. Tas pats kituose modeliuose: penki funkciniai ir keturiolika nefunkcinių reikalavimų, 22 panaudos atvejai, 16 esybių ir 18 lentelių, penki ekranai, keturi testavimo atvejai. Visa tai sieja atsekamumo matrica, 1 priedas.

### 13. Kaip tai darėme iš tikrųjų – 0:35 – B, tada A

**B:** Trumpam išeiname iš vaidmens. „Brrrūm“ – išgalvota įmonė, o tai, kaip sistema augo, – ne. Aštuonios darbo dienos, 57 pakeitimų įrašai, 106 sprendimai žurnale, kiekvienas su data ir priežastimi.

**A:** Dirbome su Claude Code: jis tikrino nuoseklumą, kalbą ir recenzavo; sprendimus priėmėme mes.

### 12 ir 14. Prašome tvirtinti – 0:30 – A ir B

**A:** Grįžkime į posėdį. Jei projektą patvirtinsite, 2026-12-07 prasideda programavimas, o sistema paleidžiama 2027-06-07 savaitę. Perėjimas staigus: dvi rezervacijų vietos – tai vėl dvigubos rezervacijos. Šiandien matėte brėžinį – motociklo dar nėra. Bet kiekviena jo linija turi priežastį, numerį ir testą.

**B:** Techninis projektas paruoštas. Prašome tvirtinti – ir klausti.

## 4. Dėstytojo klausimai

Scenarijus atsako iš anksto:

- kokią problemą sprendžia sistema (1 blokas);
- kodėl nėra prisijungimo ir registracijos, kodėl nėra mokėjimų (9 blokas);
- kodėl užimtumą tikrina tik P1 (5 blokas);
- motociklo buvimo vietos taisyklė (4 blokas);
- vienu metu pateiktos rezervacijos (8 blokas);
- pavėluotas grąžinimas ir bauda (7 blokas);
- kaip tikrinama kategorija (6 blokas);
- kaip vienas pakeitimas pereina per modelius (6 blokas);
- ar tai realizacija (11 blokas);
- kodėl perėjimas staigus (12 blokas);
- kaip naudojome dirbtinį intelektą (13 blokas).

Geriau palikti diskusijai: kodėl ne paruošta SaaS sistema, kodėl 4 analogai, kodėl maketai – HTML, mokymai (grafike 2 savaitės, reikalavime 3 valandos vienam darbuotojui), kaip dalijomės darbą, paieškos greitis esant 300 vartotojų. Atsakymai – `gynimo-klausimai.html`.

Silpnos vietos ir trumpi atsakymai:

| Klausimas | Atsakymas | Pagrindas |
|---|---|---|
| Kodėl duomenų srautų diagrama tik 0 lygio | „Septyni procesai telpa vienoje diagramoje. Procesų vidų skaido struktūrinė schema, 2 ir 3 lygiai, ir 2.2.1 algoritmai.“ | 1.5.1, 2.1.1; esminio argumento ataskaitoje nėra |
| Kodėl Cheno notacija | „Loginiame lygmenyje matyti esybės, atributai, silpnos esybės, ryšio atributas „Galioja iki“ ir išvestiniai atributai. Fiziniame – lentelės, raktai ir tipai.“ | 1.5.2, 2.1.2 |
| Kodėl nėra mobiliosios programėlės | „Sąsaja veikia nuo 360 px, klientas rezervuoja naršyklėje. Programėlė – už pirmosios versijos ribų.“ | NFR 1.3.1.1, 1.1.2; priežastis ataskaitoje neužrašyta |
| Kokia komanda slypi už 9 programavimo savaičių | „Darbai iš dalies lygiagretūs: duomenų bazė – 4 savaitės, serveris – 8, sąsaja – 7. Komandos dydžio ir sąnaudų neskaičiavome.“ | 1.1.5; nėra duomenų |
| „Tarifo ID“ lentelėje „Nuoma“ | „Jį galima išvesti iš modelio ir rezervacijos datos. Saugome kaip užfiksuotą faktą: tai tarifas, kurį klientas matė. Atitiktį tikrina taisyklė 2.2.2 skyriuje.“ | 1.5.2, 2.2.2; kaip nukrypimas ataskaitoje neįvardyta |
| „Filialo ID“ lentelėje „Motociklas“ | „Naujas motociklas turi filialą dar iki pirmos nuomos, todėl iš istorijos jo išvesti negalima – kaip ir ridos.“ | pagal analogiją su „Rida“ (1.5.2); tiesiogiai neužrašyta |
| Kas recenzavo darbą | „Claude Code: paprašėme perskaityti darbą dėstytojo akimis. Kiekvieną pastabą svarstėme patys.“ | žurnalas 2026-11-28, 2026-11-30; `.claude/agents/recenzentas.md` |
| Ar „makroservisas“ reiškia monolitinę architektūrą | „Ne. P1 – duomenų srautų diagramos procesas, o ne diegimo vienetas. Architektūros stiliaus ataskaitoje nesirenkame.“ | 1.5.1; siūlymas, reikia sutarti |
| Silpniausia vieta | „Administratoriaus dalis: PA16–PA22 neturi atskirų testavimo atvejų, ataskaitos neturi maketo.“ | 1 priedas, 3.1.2; siūlymas, reikia sutarti |

## 5. Faktai ir šaltiniai

„Žurnalas“ – `projektas/sprendimai.md`; skyrių numeriai – ataskaitos.

| Faktas | Šaltinis |
|---|---|
| 90 savaičių, 6 etapai; suderinimas 2026-11-30 – 2026-12-06; programavimas nuo 2026-12-07; paleidimas 2027-06-07 – 2027-06-13; staigus perėjimas; metai garantinės priežiūros | 1.1.5; žurnalas 2026-11-28, 2026-11-29 |
| 3 filialai, apie 40 motociklų, 15 modelių, sezonas; telefonas, el. paštas, „Facebook“; viena lentelė; 8 problemos | 1.1.1 |
| 8 svetainės, 4 analogai; KuBa Motors rezervaciją tvirtina darbuotojas; Bikerent leidžia grąžinti tik toje pačioje vietoje; „?“ reiškia „nėra duomenų“ | 1.1.1, 1.1.4 |
| Pirmos dienos sąrašas „neįeina“ (4 punktai); grąžinimas į kitą filialą grąžintas tą pačią dieną | žurnalas 2026-11-18 |
| 52 UVE, rezervacija 2027-05-12 – 2027-05-15 Vilnius → Klaipėda; užklausa 2027-05-05 – 2027-05-08 su grąžinimu Kaune ir sistemos atsakymas | 1.5.2, 2.2.1, TA1; funkcijų testų atvejai U3, U4 |
| Trys taisyklės sąlygos; filialai pasirenkami rezervuojant, vėliau – tik keičiant rezervaciją (PA4) | 1.5.2, 1.4; žurnalas 2026-11-19 |
| Perkėlimas, PA22, P6, DS7; filialų balanso ataskaita | 1.4, 1.5.1; žurnalas 2026-11-18, 2026-11-28 |
| Techninė priežiūra – laikotarpis; pirmasis duomenų srautų diagramos planas neįskaitomas; užimtumą tikrina tik P1 | žurnalas 2026-11-18, 2026-11-19; 1.5.1 |
| F 900 R: A kategorija galioja iki 2027-05-10, nuoma 2027-05-09 – 2027-05-12, atsisakymo tekstas | 2.2.1, TA2 (3 žingsnis), EKRANAS02 |
| Pojūtis, kad atsakomybė už užimtumo tikrinimą pasklido po sistemą; juokas apie makroservisą | Dmitrij pastabos 2026-11-30; žurnale užrašytas tik diagramos neįskaitomumas |
| Asmeninis pavyzdys: pažymėjimas nebegaliojo beveik pusantro mėnesio | Dmitrij žodžiai, 2026-11-30 |
| Atsisakyta kategorijų apimties sistemoje (žurnale – atributas „Lygis“, A1 < A2 < A; kategorija AM – klasifikatoriuje); užuomina formoje | žurnalas 2026-11-18; 1.5.2; 2.3.2 |
| Tikrinimas išduodant ir pakeitimų grandinė | žurnalas 2026-11-28 |
| G 310 R: 10:00 → 13:00, pakopos 10 / 25 / 60 €, 145 €, pradžia 13:20, 1 para vietoj 2 | 2.2.1, TA3, EKRANAS04; funkcijų testų atvejai S1, S2 |
| Kontrolinio taško radinys, ryšys „įkainojama“, nekeičiamas tarifas | žurnalas 2026-11-19; 1.5.2 |
| Privalomas tarpas tarp nuomų atmestas; PR 1.6.4; galutinės kainos saugojimas | žurnalas 2026-11-19; 1.6; 2.2.2 |
| Užraktas, 5 operacijos žingsniai, NFR 1.3.3.3, TA4; užraktas – ne duomenų srautas | 2.2.1, 1.3.3, 3.2 |
| Be užrakto įrašomos abi rezervacijos, su užraktu – viena; demonstracija su 52 UVE (pirma be užrakto, tada su užraktu); atsakymo tekstas | žurnalas 2026-11-19; `db/lygiagreti_rezervacija.sh`; paleista 2026-11-30 |
| Išimta: prisijungimų žurnalas (15 → 14 esybių), mokėjimo faktas | žurnalas 2026-11-18, 2026-11-28; 1.1.2 |
| 5 FR, 14 NFR, 4 PR, 22 PA; duomenų srautų diagramoje 3 išorės objektai, 7 procesai, 8 saugyklos, 50 srautų; 16 esybių, 18 lentelių, 5 ekranai, 4 TA | 1.2–1.6, 2.2.2, 2.3.2, 3.2 |
| Matricos eilutė PA9 | 1 priedas |
| 16 / 24 / 12, apie 8 s; duomenų bazė – ne ataskaitos dalis; duomenų bazių valdymo sistema nepasirinkta | žurnalas 2026-11-19, 2026-11-28; 2.2.2; paleista 2026-11-30 |
| Pradinis planas – remtis laboratorinio darbo ER diagramomis; tą pačią dieną jos tapo idėjų šaltiniu, o ne pagrindu | žurnalas 2026-11-18 |
| 8 darbo dienos, 57 pakeitimų įrašai, 106 sprendimai | žurnalas; `git log` |
| Formuluotė apie Claude Code; prisipažinimas dėl apimties | žurnalas 2026-11-30; lydraštis dėstytojui (2026-11-29) |

## 6. Sutarta ir ką prisiminti

Sutarta 2026-11-30 (klausimai, dėl kurių pastabų nebuvo, laikomi priimtais):

- **Kalbėtojai.** A – Antanas, B – Dmitrij.
- **8 blokas.** Žurnale sprendimas dėl užrakto užrašytas anksčiau nei bandymas duomenų bazėje, ir niekur nepasakyta, kad iš pradžių patikrinimą laikėme pakankamu. Todėl tekste – „Atrodytų…“ ir „tai parodė bandomoji duomenų bazė“, o ne „suklydome“.
- **Demonstracija.** `db/lygiagreti_rezervacija.sh` pirma rodo bandymą be užrakto, tada su užraktu – kaip 8 bloko tekste.
- **Recenzentas.** 13 bloke jis neįvardijamas; į klausimą „kas recenzavo“ atsakoma pagal 4 skyriaus lentelę.
- **1 bloko scena** – 1.1.1 skyriaus problemos iliustracija, o ne dokumentuotas atvejis.
- **Mobilioji programėlė ir silpniausia vieta.** Abi formuluotės pasiūlytos rengiant scenarijų, ataskaitoje jų nėra.
- **Terminas 2026-11-23** 13 bloke neminimas.
- **13 bloko skaidrė.** Tikslių datų tekste nebėra, todėl datų juosta 2026-11-18 – 2026-11-29 lieka ekrane: 0 bloke pažadame pasakyti, kada dirbome patys.
- **Juokas apie mikroservisus.** „Mikroservisai“ – šnekamoji forma; norminis terminas – „mikropaslaugos“.
- **9 blokas.** Sakinys „Esybių buvo penkiolika, liko keturiolika“ pakeistas į „Loginėje ER diagramoje – viena esybe mažiau“: 10 bloke minimos 16 esybių (Gamintojas ir Motociklo tipas atsirado vėliau), todėl skaičiai klausytojui prieštaravo.
- **10 minučių versija** (2026-12-01): pranešimui skiriama 10 min. be klausimų. Pilna versija paliekama, 10 minučių – atskira skaidrių versija `gynimas/skaidres-4/` (3 skyrius). Prisipažinimas dėl apimties 10 minučių versijoje nesakomas – tik jei paklaus.
- **Žodis „suklydome“** nevartojamas: 0 bloke – „ką teko keisti“, 5 bloke – „Pirmas planas buvo kitoks“.
- **Skaidrės.** Pagal šį scenarijų – `gynimas/skaidres-3/` (pilna versija). Juokas apie makroservisą – tik balsu, ekrane jo nėra. Prieš kiekvieną scenarijų – viršelis su piešiniu; jame tariamas ankstesnio bloko perėjimo sakinys, todėl laikas nesikeičia. 1 ir 8 blokuose – tie patys du klientai. Srautas P3 → DS4 diagramoje rodomas tik nuo 6 bloko (atsirado 2026-11-28). 10 minučių versija – atskira skaidrių versija `gynimas/skaidres-4/`; pilnoje versijoje paslėpta skaidrė „Dar trys scenarijai“ lieka nenaudojama.

Ką prisiminti:

- **Trys kalendoriai.** Bandomųjų duomenų pavyzdžiai datuoti 2027 m. geguže, t. y. iki paleidimo 2027-06-07. 4 bloke vieną kartą pasakyta „bandomieji duomenys“; šiam klausimui reikia būti pasiruošus.
- **Kategorija AM.** Žurnale (2026-11-18) lygis užrašytas kaip A1 < A2 < A, be AM; 6 bloko sakinys „A kategorija apima A2, A1 ir AM“ remiasi kategorijų klasifikatoriumi (1.5.2) ir Dmitrij žodžiais.
