# Gynimas

Medžiaga darbo gynimui (2026-12-02, trečiadienis). Į ataskaitą neįeina.

| Kelias | Kas tai |
|---|---|
| `scenarijus.md` | Gynimo kalbos scenarijus: gynimas kaip techninio projekto suderinimo posėdis, 15 blokų (apie 23,5 min.), 10 minučių versija, dėstytojo klausimai, faktų šaltiniai. Skaidrės daromos pagal jį |
| `skaidres-3/project/` | Trečioji, pagrindinė skaidrių versija „Techninio projekto suderinimas“, pagal scenarijų: duomenų srautų diagrama auga nuo mažiausios sistemos (2 vartotojai, 3 procesai, 5 saugyklos) iki visos per penkis scenarijus; kampe – skaitiklis „Vartotojai / Procesai / Saugyklos / Srautai“. Kalbėtojo pastabose – scenarijaus tekstas su A / B, blokų laiku ir paspaudimais. Gale – atsarginės skaidrės ir paslėpta 10 minučių versijos skaidrė „Dar trys scenarijai“ |
| `diagramos/` | Diagramų kopijos 3 versijos skaidrėms (`dsd-*` – duomenų srautų diagramos etapai, `er-*` – loginės ER iškarpos), `.drawio` ir PNG. Sugeneruotos `make gynimo-diagramos` (`irankiai/gynimo_diagramos.py`); originalai `artefaktai/` nekeičiami, nes į juos nurodo ataskaita |
| `skaidres-1/project/` | Pirmoji skaidrių versija: viršelis su trimis filialais, trys dalys (analizė, projektas, patikra), atsarginės skaidrės klausimams ir demonstracijai |
| `skaidres-2/project/` | Antroji versija „Dvi kelionės“: per visą pristatymą sekamas motociklas 52 UVE (Honda CB500 Hornet, Vilnius → Klaipėda), dalių pradžioje – mūsų darbo žurnalo įrašai, pabaigoje – skaidrė „Kelionės žurnalas“ |
| `vaizdai.json`, `vaizdai/` | Kurie saugyklos paveikslai naudojami skaidrėse (`/_blob/<id>` → failas); `vaizdai/` – dviejų maketų iškarpos, kurių `artefaktai/` nėra |
| `gynimo-klausimai.html` | Tikėtini dėstytojo klausimai su trumpais atsakymais ir nuorodomis į ataskaitos skyrius |

Skaidrės sukurtos „Claude“ skaidrių artefaktuose (privatūs, atidaro tik savininkas ir tie, kuriems jie pasidalinti): 3 versija – https://claude.ai/artifact/XNgc4ZXcvmEKjL73DVXprF, 2 versija – https://claude.ai/artifact/99ubvnEyew7EYVTqWKxid3, 1 versija – https://claude.ai/artifact/ChqnnFra7pypporrUKPjMR. Šiame aplanke – jų šaltiniai: `deck.json` (skaidrių eilė, skyriai, šriftai), `deck.css` (bendras stilius), `slides/<id>.html` (po vieną skaidrę; `<aside>` – kalbėtojo pastabos su laiku ir paspaudimų skaičiumi; `hidden` – paslėpta skaidrė). PDF ar PPTX eksportuojami iš artefakto („Share › Export“) ir dedami čia kaip `skaidres-N.pdf`; eksporte paspaudimu rodomi elementai gali būti rodomi iš karto.

Peržiūra naršyklėje be artefakto: `python3 irankiai/skaidriu_perziura.py gynimas/skaidres-3 perziura.html` (paveikslai imami iš saugyklos pagal `vaizdai.json`, ekrano nuotraukos komanda – skripto pradžioje). Peržiūroje paspaudimu rodomi elementai rodomi iš karto, paslėptos skaidrės nerodomos.

Pakeitus `artefaktai/09-dsd.drawio` ar `artefaktai/08-loginis-er.drawio`: `make gynimo-diagramos`, tada naujus PNG įkelti į artefaktą ir atnaujinti `/_blob/<id>` skaidrėse bei `vaizdai.json`.

Demonstracijai (8 ir 11 blokai, skaidrė „Demonstracija“): prieš gynimą `open -a OrbStack` ir `make db-up`; komandos ir laukiami atsakymai – tos skaidrės pastabose. Jei gyva demonstracija nevyksta, ta pati išvestis – skaidrėse „Be užrakto – dvi, su užraktu – viena“ ir „Kaip patikrinome“.
