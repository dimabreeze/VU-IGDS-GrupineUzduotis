-- Motociklų nuomos IS: statistinės ataskaitos vadovui (PA21 „Formuoti statistines ataskaitas“, FR 1.2.5;
-- ataskaitų sąrašas – artefaktai/07-panaudos-atvejai.md). Savikontrolei, ataskaitoje nepateikiama.
-- Įkeliama po darbas/schema.sql, darbas/duomenys.sql ir darbas/funkcijos.sql (naudojama funkcija "dabar").
--
-- Visos funkcijos tik skaito duomenis. Parametrai: laikotarpis nuo–iki (abi dienos imtinai) ir, kur prasminga,
-- filialas (NULL – visi filialai). Ataskaitos skaičiuojamos tik iš jau saugomų duomenų.
-- Pavyzdžiai – darbas/ataskaitu_pavyzdziai.sql, suderinamumo patikra – darbas/ataskaitu_testai.sql.

-- Pagalbinė: kiek parų laikotarpis [pradzia, pabaiga) sutampa su ataskaitos laikotarpiu [nuo, iki + 1 d.).
CREATE OR REPLACE FUNCTION "sutampaParu"(pradzia TIMESTAMP, pabaiga TIMESTAMP, nuo DATE, iki DATE)
RETURNS DECIMAL LANGUAGE sql IMMUTABLE AS $$
    SELECT GREATEST(0, EXTRACT(EPOCH FROM LEAST(pabaiga, (iki + 1)::TIMESTAMP) - GREATEST(pradzia, nuo::TIMESTAMP)))
           / 86400
$$;

-- 1. Pajamos: užbaigtos nuomos, grąžintos per laikotarpį, pagal išdavimo filialą, modelį ir grąžinimo mėnesį.
-- „Galutinė kaina“ jau apima baudą, todėl baudos rodomos atskirai kaip pajamų dalis, o ne pridedamos.
CREATE OR REPLACE FUNCTION "ataskaitaPajamos"(nuo DATE, iki DATE, "filialasId" INTEGER DEFAULT NULL)
RETURNS TABLE (filialas VARCHAR, modelis VARCHAR, menuo TEXT, nuomos BIGINT, pajamos DECIMAL, baudos DECIMAL)
LANGUAGE sql STABLE AS $$
    SELECT f."Miestas", (ga."Pavadinimas" || ' ' || mm."Pavadinimas")::VARCHAR, to_char(g."Laikas", 'YYYY-MM'),
           COUNT(*), SUM(g."Galutinė kaina"), SUM(g."Bauda")
    FROM "Nuoma" n
    JOIN "Grąžinimas" g ON g."Nuomos ID" = n."ID"
    JOIN "Filialas" f ON f."ID" = n."Išdavimo filialo ID"
    JOIN "Motociklas" m ON m."ID" = n."Motociklo ID"
    JOIN "Motociklo modelis" mm ON mm."ID" = m."Modelio ID"
    JOIN "Gamintojas" ga ON ga."ID" = mm."Gamintojo ID"
    WHERE g."Laikas" >= nuo AND g."Laikas" < iki + 1
      AND ("filialasId" IS NULL OR n."Išdavimo filialo ID" = "filialasId")
    GROUP BY 1, 2, 3
    ORDER BY 1, 3, 2
$$;

-- 2. Rezervacijų kanalai: per laikotarpį sukurtos rezervacijos pagal sukūrimo mėnesį – kiek sudarė patys klientai
-- internetu („Užregistravusio darbuotojo ID“ tuščias), kiek užregistravo darbuotojai, kiek atšaukta.
CREATE OR REPLACE FUNCTION "ataskaitaKanalai"(nuo DATE, iki DATE, "filialasId" INTEGER DEFAULT NULL)
RETURNS TABLE (menuo TEXT, rezervacijos BIGINT, internetu BIGINT, darbuotoju BIGINT, atsauktos BIGINT,
               "internetuProc" DECIMAL)
LANGUAGE sql STABLE AS $$
    SELECT to_char(n."Sukūrimo laikas", 'YYYY-MM'), COUNT(*),
           COUNT(*) FILTER (WHERE n."Užregistravusio darbuotojo ID" IS NULL),
           COUNT(*) FILTER (WHERE n."Užregistravusio darbuotojo ID" IS NOT NULL),
           COUNT(*) FILTER (WHERE n."Būsena" = 'atšaukta'),
           ROUND(100.0 * COUNT(*) FILTER (WHERE n."Užregistravusio darbuotojo ID" IS NULL) / COUNT(*), 1)
    FROM "Nuoma" n
    WHERE n."Sukūrimo laikas" >= nuo AND n."Sukūrimo laikas" < iki + 1
      AND ("filialasId" IS NULL OR n."Išdavimo filialo ID" = "filialasId")
    GROUP BY 1
    ORDER BY 1
$$;

-- 3. Pavėluoti grąžinimai pagal grąžinimo filialą ir mėnesį: grąžinimų skaičius, kiek pavėluota,
-- vidutinis vėlavimas (val., tik pavėluotų) ir baudų suma.
CREATE OR REPLACE FUNCTION "ataskaitaVelavimai"(nuo DATE, iki DATE, "filialasId" INTEGER DEFAULT NULL)
RETURNS TABLE (filialas VARCHAR, menuo TEXT, grazinimai BIGINT, pavelavo BIGINT, "vidutinisVelavimasVal" DECIMAL,
               baudos DECIMAL)
LANGUAGE sql STABLE AS $$
    SELECT f."Miestas", to_char(g."Laikas", 'YYYY-MM'), COUNT(*),
           COUNT(*) FILTER (WHERE g."Laikas" > n."Planuojama pabaiga"),
           ROUND(AVG(EXTRACT(EPOCH FROM g."Laikas" - n."Planuojama pabaiga") / 3600)
                 FILTER (WHERE g."Laikas" > n."Planuojama pabaiga"), 1),
           SUM(g."Bauda")
    FROM "Nuoma" n
    JOIN "Grąžinimas" g ON g."Nuomos ID" = n."ID"
    JOIN "Filialas" f ON f."ID" = n."Grąžinimo filialo ID"
    WHERE g."Laikas" >= nuo AND g."Laikas" < iki + 1
      AND ("filialasId" IS NULL OR n."Grąžinimo filialo ID" = "filialasId")
    GROUP BY 1, 2
    ORDER BY 1, 2
$$;

-- 4a. Grąžinimai į kitą filialą pagal filialų porą (išdavimo → grąžinimo), grąžinta per laikotarpį.
CREATE OR REPLACE FUNCTION "ataskaitaGrazinimaiKitur"(nuo DATE, iki DATE)
RETURNS TABLE ("isFilialo" VARCHAR, "iFiliala" VARCHAR, nuomos BIGINT)
LANGUAGE sql STABLE AS $$
    SELECT fi."Miestas", fg."Miestas", COUNT(*)
    FROM "Nuoma" n
    JOIN "Grąžinimas" g ON g."Nuomos ID" = n."ID"
    JOIN "Filialas" fi ON fi."ID" = n."Išdavimo filialo ID"
    JOIN "Filialas" fg ON fg."ID" = n."Grąžinimo filialo ID"
    WHERE n."Išdavimo filialo ID" <> n."Grąžinimo filialo ID"
      AND g."Laikas" >= nuo AND g."Laikas" < iki + 1
    GROUP BY 1, 2
    ORDER BY 1, 2
$$;

-- 4b. Kiek motociklų dėl grąžinimų į kitą filialą kiekviename filiale padaugėjo (atvyko) ir sumažėjo (išvyko);
-- pagal skirtumą planuojami perkėlimai (PA22).
CREATE OR REPLACE FUNCTION "ataskaitaFilialuBalansas"(nuo DATE, iki DATE)
RETURNS TABLE (filialas VARCHAR, atvyko BIGINT, isvyko BIGINT, skirtumas BIGINT)
LANGUAGE sql STABLE AS $$
    WITH kitur AS (
        SELECT n."Išdavimo filialo ID" AS is_fil, n."Grąžinimo filialo ID" AS i_fil
        FROM "Nuoma" n JOIN "Grąžinimas" g ON g."Nuomos ID" = n."ID"
        WHERE n."Išdavimo filialo ID" <> n."Grąžinimo filialo ID"
          AND g."Laikas" >= nuo AND g."Laikas" < iki + 1
    )
    SELECT f."Miestas",
           (SELECT COUNT(*) FROM kitur WHERE i_fil = f."ID"),
           (SELECT COUNT(*) FROM kitur WHERE is_fil = f."ID"),
           (SELECT COUNT(*) FROM kitur WHERE i_fil = f."ID") - (SELECT COUNT(*) FROM kitur WHERE is_fil = f."ID")
    FROM "Filialas" f
    ORDER BY f."ID"
$$;

-- 5. Motociklų naudojimas: kiekvieno naudojamo motociklo per laikotarpį grąžintų nuomų skaičius ir nuvažiuoti
-- kilometrai (grąžinimo ir išdavimo ridų skirtumas), nuomos ir techninės priežiūros paros laikotarpyje.
-- Nuomos paros – nuo išdavimo iki grąžinimo (vykstančios nuomos – iki dabartinio laiko).
-- Filialas – dabartinis motociklo filialas.
CREATE OR REPLACE FUNCTION "ataskaitaMotocikluNaudojimas"(nuo DATE, iki DATE, "filialasId" INTEGER DEFAULT NULL)
RETURNS TABLE (motociklas VARCHAR, modelis VARCHAR, filialas VARCHAR, nuomos BIGINT, km BIGINT,
               "nuomosParos" DECIMAL, "prieziurosParos" DECIMAL)
LANGUAGE sql STABLE AS $$
    SELECT m."Valstybinis numeris", (ga."Pavadinimas" || ' ' || mm."Pavadinimas")::VARCHAR, f."Miestas",
           (SELECT COUNT(*) FROM "Nuoma" n JOIN "Grąžinimas" g ON g."Nuomos ID" = n."ID"
            WHERE n."Motociklo ID" = m."ID" AND g."Laikas" >= nuo AND g."Laikas" < iki + 1),
           (SELECT COALESCE(SUM(g."Rida" - i."Rida"), 0) FROM "Nuoma" n
            JOIN "Išdavimas" i ON i."Nuomos ID" = n."ID" JOIN "Grąžinimas" g ON g."Nuomos ID" = n."ID"
            WHERE n."Motociklo ID" = m."ID" AND g."Laikas" >= nuo AND g."Laikas" < iki + 1),
           (SELECT ROUND(COALESCE(SUM("sutampaParu"(i."Laikas", COALESCE(g."Laikas", "dabar"()), nuo, iki)), 0), 1)
            FROM "Nuoma" n JOIN "Išdavimas" i ON i."Nuomos ID" = n."ID"
            LEFT JOIN "Grąžinimas" g ON g."Nuomos ID" = n."ID"
            WHERE n."Motociklo ID" = m."ID"),
           (SELECT ROUND(COALESCE(SUM("sutampaParu"(tp."Pradžia", tp."Pabaiga", nuo, iki)), 0), 1)
            FROM "Techninė priežiūra" tp WHERE tp."Motociklo ID" = m."ID")
    FROM "Motociklas" m
    JOIN "Motociklo modelis" mm ON mm."ID" = m."Modelio ID"
    JOIN "Gamintojas" ga ON ga."ID" = mm."Gamintojo ID"
    JOIN "Filialas" f ON f."ID" = m."Filialo ID"
    WHERE m."Naudojamas" AND ("filialasId" IS NULL OR m."Filialo ID" = "filialasId")
    ORDER BY f."ID", 2, 1
$$;
