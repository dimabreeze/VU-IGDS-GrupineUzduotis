# Gynimas

Medžiaga darbo gynimui (2026-12-02, trečiadienis). Į ataskaitą neįeina.

| Kelias | Kas tai |
|---|---|
| `skaidres-1/project/` | Pirmoji skaidrių versija: viršelis su trimis filialais, trys dalys (analizė, projektas, patikra), atsarginės skaidrės klausimams ir demonstracijai |
| `skaidres-2/project/` | Antroji versija „Dvi kelionės“: per visą pristatymą sekamas motociklas 52 UVE (Honda CB500 Hornet, Vilnius → Klaipėda), dalių pradžioje – mūsų darbo žurnalo įrašai, pabaigoje – skaidrė „Kelionės žurnalas“ |
| `vaizdai.json`, `vaizdai/` | Kurie saugyklos paveikslai naudojami skaidrėse (`/_blob/<id>` → failas); `vaizdai/` – dviejų maketų iškarpos, kurių `artefaktai/` nėra |
| `scenarijus.md` | Gynimo kalbos scenarijus: gynimas kaip techninio projekto suderinimo posėdis, 15 blokų (apie 23,5 min.), 10 minučių versija, dėstytojo klausimai, faktų šaltiniai |
| `gynimo-klausimai.html` | Tikėtini dėstytojo klausimai su trumpais atsakymais ir nuorodomis į ataskaitos skyrius |
| `lydrastis.md` | Lydraštis, su kuriuo ataskaita išsiųsta dėstytojui |

Skaidrės sukurtos „Claude“ skaidrių artefaktuose (privatūs, atidaro tik savininkas ir tie, kuriems jie pasidalinti): 1 versija – https://claude.ai/artifact/ChqnnFra7pypporrUKPjMR, 2 versija – https://claude.ai/artifact/99ubvnEyew7EYVTqWKxid3. Šiame aplanke – jų šaltiniai: `deck.json` (skaidrių eilė, skyriai, šriftai), `deck.css` (bendras stilius), `slides/<id>.html` (po vieną skaidrę; `<aside>` – kalbėtojo pastabos su laiku ir paspaudimų skaičiumi). PDF ar PPTX eksportuojami iš artefakto („Share › Export“) ir dedami čia kaip `skaidres-1.pdf`, `skaidres-2.pdf`.

Peržiūra naršyklėje be artefakto: `python3 irankiai/skaidriu_perziura.py gynimas/skaidres-2 perziura.html` (paveikslai imami iš saugyklos pagal `vaizdai.json`, ekrano nuotraukos komanda – skripto pradžioje).

Demonstracijai (skaidrė „Demonstracija“): prieš gynimą `open -a OrbStack` ir `make db-up`; komandos ir laukiami atsakymai – tos skaidrės pastabose.
