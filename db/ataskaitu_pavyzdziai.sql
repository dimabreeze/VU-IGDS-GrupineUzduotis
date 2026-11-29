-- Motociklų nuomos IS: statistinių ataskaitų (db/ataskaitos.sql) pavyzdžiai su bandomaisiais duomenimis –
-- 2026 m. nuomos sezonas (2026-04-01 – 2026-10-31). Vykdoma psql (naudojamos \echo ir \pset komandos).
-- Eilutė „-- pdf: <pavadinimas>“ – iš šios užklausos irankiai/ataskaitu_pdf.py sukuria artefaktai/12-ataskaitu-pavyzdziai/<pavadinimas>.pdf ir .png.

SET motonuoma.dabar = '2026-11-19 12:00';
\pset footer off

-- pdf: pajamos-filialai
\echo '== 1. Pajamos pagal filialą ir mėnesį (2026 m. sezonas)'
SELECT filialas AS "Filialas", menuo AS "Mėnuo", SUM(nuomos) AS "Nuomos", SUM(pajamos) AS "Pajamos, €",
       SUM(baudos) AS "Iš jų baudos, €"
FROM "ataskaitaPajamos"('2026-04-01', '2026-10-31')
GROUP BY 1, 2 ORDER BY 1, 2;

-- pdf: pajamos-modeliai
\echo '== 1. Pajamos pagal modelį (2026 m. sezonas, visi filialai)'
SELECT modelis AS "Modelis", SUM(nuomos) AS "Nuomos", SUM(pajamos) AS "Pajamos, €", SUM(baudos) AS "Iš jų baudos, €"
FROM "ataskaitaPajamos"('2026-04-01', '2026-10-31')
GROUP BY 1 ORDER BY 3 DESC;

-- pdf: rezervaciju-kanalai
\echo '== 2. Rezervacijų kanalai pagal sukūrimo mėnesį (2026-01-01 – 2026-11-19)'
SELECT menuo AS "Mėnuo", rezervacijos AS "Rezervacijos", internetu AS "Internetu", darbuotoju AS "Darbuotojų",
       atsauktos AS "Atšauktos", "internetuProc" AS "Internetu, %"
FROM "ataskaitaKanalai"('2026-01-01', '2026-11-19');

-- pdf: pavelavimai
\echo '== 3. Pavėluoti grąžinimai pagal grąžinimo filialą ir mėnesį (2026 m. sezonas)'
SELECT filialas AS "Filialas", menuo AS "Mėnuo", grazinimai AS "Grąžinimai", pavelavo AS "Pavėluota",
       "vidutinisVelavimasVal" AS "Vid. vėlavimas, val.", baudos AS "Baudos, €"
FROM "ataskaitaVelavimai"('2026-04-01', '2026-10-31');

-- pdf: grazinimai-kitur
\echo '== 4. Grąžinimai į kitą filialą (2026 m. sezonas)'
SELECT "isFilialo" AS "Iš filialo", "iFiliala" AS "Į filialą", nuomos AS "Nuomos"
FROM "ataskaitaGrazinimaiKitur"('2026-04-01', '2026-10-31');

-- pdf: filialu-balansas
\echo '== 4. Filialų balansas dėl grąžinimų į kitą filialą (2026 m. sezonas)'
SELECT filialas AS "Filialas", atvyko AS "Atvyko", isvyko AS "Išvyko", skirtumas AS "Skirtumas"
FROM "ataskaitaFilialuBalansas"('2026-04-01', '2026-10-31');

-- pdf: motociklu-naudojimas
\echo '== 5. Motociklų naudojimas (2026 m. sezonas)'
SELECT filialas AS "Filialas", motociklas AS "Motociklas", modelis AS "Modelis", nuomos AS "Nuomos", km AS "Km",
       "nuomosParos" AS "Nuomos paros", "prieziurosParos" AS "Priežiūros paros"
FROM "ataskaitaMotocikluNaudojimas"('2026-04-01', '2026-10-31');
