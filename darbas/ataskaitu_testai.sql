-- Motociklų nuomos IS: statistinių ataskaitų (darbas/ataskaitos.sql) patikra su bandomaisiais duomenimis.
-- Kiekvienoje eilutėje stulpelis „Sutampa“ turi būti true. Vykdoma įkėlus schema.sql, duomenys.sql,
-- funkcijos.sql ir ataskaitos.sql.
-- A1–A3 – konkretūs atvejai iš 3 testavimo atvejo (nuomos 631 ir 632, BMW G 310 R 82 HNU, Vilnius, 2026-11);
-- A4–A12 – ataskaitų sumos lyginamos su tiesiogiai iš lentelių suskaičiuotomis (2026 m. sezonas).

SET motonuoma.dabar = '2026-11-19 12:00';

WITH atvejai (nr, atvejis, tiketina, gauta) AS (
    SELECT 'A1', 'Pajamos, Vilnius 2026-11: nuomos 631 (145 €, iš jų bauda 25 €) ir 632 (60 €)',
           'BMW G 310 R 2026-11: 2 / 205.00 / 25.00',
           (SELECT string_agg(modelis || ' ' || menuo || ': ' || nuomos || ' / ' || pajamos || ' / ' || baudos, '; ')
            FROM "ataskaitaPajamos"('2026-11-01', '2026-11-19', 1))
    UNION ALL
    SELECT 'A2', 'Vėlavimai, Vilnius 2026-11: 631 grąžinta 3 val. vėliau, 632 – laiku', '2 / 1 / 3.0 / 25.00',
           (SELECT grazinimai || ' / ' || pavelavo || ' / ' || "vidutinisVelavimasVal" || ' / ' || baudos
            FROM "ataskaitaVelavimai"('2026-11-01', '2026-11-19', 1))
    UNION ALL
    SELECT 'A3', 'Naudojimas, 82 HNU 2026-11: 2 nuomos, 400 + 115 km', '2 / 515',
           (SELECT nuomos || ' / ' || km FROM "ataskaitaMotocikluNaudojimas"('2026-11-01', '2026-11-19', 1)
            WHERE motociklas = '82 HNU')
    UNION ALL
    SELECT 'A4', 'Pajamos: nuomų skaičius lygus grąžinimų per sezoną skaičiui',
           (SELECT COUNT(*)::TEXT FROM "Grąžinimas" WHERE "Laikas" >= '2026-04-01' AND "Laikas" < '2026-11-01'),
           (SELECT SUM(nuomos)::TEXT FROM "ataskaitaPajamos"('2026-04-01', '2026-10-31'))
    UNION ALL
    SELECT 'A5', 'Pajamos: suma lygi grąžinimų „Galutinė kaina“ sumai, baudos – „Bauda“ sumai',
           (SELECT SUM("Galutinė kaina") || ' / ' || SUM("Bauda") FROM "Grąžinimas"
            WHERE "Laikas" >= '2026-04-01' AND "Laikas" < '2026-11-01'),
           (SELECT SUM(pajamos) || ' / ' || SUM(baudos) FROM "ataskaitaPajamos"('2026-04-01', '2026-10-31'))
    UNION ALL
    SELECT 'A6', 'Pajamos: filialo filtras – filialų sumos lygios bendrai sumai',
           (SELECT SUM(pajamos)::TEXT FROM "ataskaitaPajamos"('2026-04-01', '2026-10-31')),
           (SELECT (SUM(p.pajamos))::TEXT FROM "Filialas" f CROSS JOIN LATERAL "ataskaitaPajamos"('2026-04-01', '2026-10-31', f."ID") p)
    UNION ALL
    SELECT 'A7', 'Kanalai: internetu + darbuotojų = visos rezervacijos (nesutampančių mėnesių)', '0',
           (SELECT COUNT(*)::TEXT FROM "ataskaitaKanalai"('2026-01-01', '2026-11-19') WHERE internetu + darbuotoju <> rezervacijos)
    UNION ALL
    SELECT 'A8', 'Kanalai: rezervacijų skaičius lygus per laikotarpį sukurtų nuomų skaičiui',
           (SELECT COUNT(*)::TEXT FROM "Nuoma" WHERE "Sukūrimo laikas" >= '2026-01-01' AND "Sukūrimo laikas" < '2026-11-20'),
           (SELECT SUM(rezervacijos)::TEXT FROM "ataskaitaKanalai"('2026-01-01', '2026-11-19'))
    UNION ALL
    SELECT 'A9', 'Vėlavimai: pavėluotų grąžinimų skaičius ir baudos sutampa su lentelėmis',
           (SELECT COUNT(*) FILTER (WHERE g."Laikas" > n."Planuojama pabaiga") || ' / ' || SUM(g."Bauda")
            FROM "Nuoma" n JOIN "Grąžinimas" g ON g."Nuomos ID" = n."ID"
            WHERE g."Laikas" >= '2026-04-01' AND g."Laikas" < '2026-11-01'),
           (SELECT SUM(pavelavo) || ' / ' || SUM(baudos) FROM "ataskaitaVelavimai"('2026-04-01', '2026-10-31'))
    UNION ALL
    SELECT 'A10', 'Grąžinimai į kitą filialą: porų suma lygi tokių nuomų skaičiui',
           (SELECT COUNT(*)::TEXT FROM "Nuoma" n JOIN "Grąžinimas" g ON g."Nuomos ID" = n."ID"
            WHERE n."Išdavimo filialo ID" <> n."Grąžinimo filialo ID" AND g."Laikas" >= '2026-04-01' AND g."Laikas" < '2026-11-01'),
           (SELECT SUM(nuomos)::TEXT FROM "ataskaitaGrazinimaiKitur"('2026-04-01', '2026-10-31'))
    UNION ALL
    SELECT 'A11', 'Filialų balansas: atvyko = išvyko = grąžinimų į kitą filialą, skirtumų suma 0',
           (SELECT SUM(nuomos) || ' / ' || SUM(nuomos) || ' / 0' FROM "ataskaitaGrazinimaiKitur"('2026-04-01', '2026-10-31')),
           (SELECT SUM(atvyko) || ' / ' || SUM(isvyko) || ' / ' || SUM(skirtumas) FROM "ataskaitaFilialuBalansas"('2026-04-01', '2026-10-31'))
    UNION ALL
    SELECT 'A12', 'Naudojimas: kilometrų suma lygi grąžinimo ir išdavimo ridų skirtumų sumai',
           (SELECT SUM(g."Rida" - i."Rida")::TEXT FROM "Nuoma" n JOIN "Išdavimas" i ON i."Nuomos ID" = n."ID"
            JOIN "Grąžinimas" g ON g."Nuomos ID" = n."ID" WHERE g."Laikas" >= '2026-04-01' AND g."Laikas" < '2026-11-01'),
           (SELECT SUM(km)::TEXT FROM "ataskaitaMotocikluNaudojimas"('2026-04-01', '2026-10-31'))
)
SELECT nr AS "Nr.", atvejis AS "Atvejis", tiketina AS "Tikėtina", gauta AS "Gauta", tiketina = gauta AS "Sutampa"
FROM atvejai;
