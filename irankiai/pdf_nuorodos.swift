// Word (macOS) eksportuodamas PDF sugadina dalį vidinių nuorodų:
//   1) kai kurioms įrašo paskirties objektą, kurio PDF faile nėra (/Dest 1694 0 R be „1694 0 obj“), –
//      tokia nuoroda niekur neveda (pvz., į antraštes, po kurių eina didelis paveikslas);
//   2) žymei puslapio apačioje kartais nurodo kitą puslapį (pvz., turinio eilutė „1.1.2. IS tikslai“).
// Įrankis kiekvienai vidinei nuorodai pagal jos tekstą nustato, kas turi būti paskirties puslapyje:
//   turinio eilutė „3.2. Testavimo atvejai ..... 76“ -> eilutė „3.2. Testavimo atvejai“;
//   skyrius „1.1.4“, ekranas „EKRANAS01“            -> eilutė, prasidedanti „1.1.4. “ / „EKRANAS01. “;
//   „FR 1.2.1“, „NFR 1.3.3.3“, „PR 1.6.1“                -> „FR 1.2.1 Reikalavimo tipas…“ (reikalavimo lentelė);
//   „Ganto diagrama, 5.4“                           -> Ganto diagramos paveikslo pavadinimas;
//   „TA2“                                           -> „Testavimo atvejo Nr. 2“ (TA lentelės pirmas langelis);
//   „PA1“, „P1“, „DS1“, „E1“                         -> eilutė „PA1 …“ (lentelės eilutė);
//   „[12]“, „3“ (skyrius), „1 priedas“              -> eilutė „[12] “ / „3. “ / „1 priedas. “;
//   „5“ (@pav:, @lent: nuoroda)                     -> pavadinimas „5 pav. “ / „5 lentelė. “.
// Antraštės, reikalavimai, TA ir ekranai dokumente yra vienoje vietoje – nuoroda nukreipiama ten, kur jie iš
// tikrųjų yra (Word kartais nurodo puslapį, esantį 1–2 puslapiais toliau). Lentelių eilutės (PA, P, DS, E) ir
// šaltiniai – artimiausias puslapis nuo Word nurodytojo (±2), kuriame yra tas tekstas. Neradus – klaida.
// Paskirties vieta puslapyje nustatoma visoms nuorodoms, net jei Word nurodė tinkamą puslapį: Word taško aukštis
// dažnai yra eilute (kartais ir keliais šimtais taškų) žemiau tikslo, todėl žiūryklė tikslą nuslinkdavo už viršaus.
// Taškas – 12 pt virš tikslo eilutės; paveikslui – jo viršus (po ankstesne teksto eilute virš pavadinimo),
// lentelei – Word nurodytas taškas, jei jis tame pačiame puslapyje virš pavadinimo.
// Naudojimas: pdf_nuorodos ataskaita.pdf
import Foundation
import PDFKit

let path = CommandLine.arguments[1]
guard let doc = PDFDocument(url: URL(fileURLWithPath: path)) else { fatalError("KLAIDA: neatidaromas \(path)") }

// visi tarpai (tabuliacija, nelaužomas tarpas, eilutės lūžis) – vienas paprastas tarpas
func norm(_ s: String) -> String {
    s.components(separatedBy: .whitespacesAndNewlines).filter { !$0.isEmpty }.joined(separator: " ")
}

// puslapiai su turiniu (TURINYS) – juose paskirties neieškoma
var tocPages = Set<Int>()
for i in 0..<min(6, doc.pageCount) where (doc.page(at: i)?.string ?? "").contains("....") { tocPages.insert(i) }

typealias Test = (String) -> Bool   // ar (normalizuota) eilutė yra paskirtis

// taisyklė pagal nuorodos tekstą; global – ar paskirtis vienintelė dokumente (galima ieškoti visur)
func rule(_ raw: String) -> (test: Test, global: Bool)? {
    var t = raw.trimmingCharacters(in: .whitespacesAndNewlines)
    if let r = t.range(of: #"\s*\.{3,}[\s\S]*$"#, options: .regularExpression) {    // turinio eilutė
        let title = norm(String(t[..<r.lowerBound]))
        // ilga antraštė gali būti perkelta į kitą eilutę – tinka ir jos pirmoji eilutė
        return ({ $0 == title || ($0.count >= 12 && title.hasPrefix($0 + " ")) }, true)
    }
    if t.contains("Ganto") || t.contains("diagrama,") {   // „Ganto diagrama, 5.4“ (gali būti perkelta į kitą eilutę)
        return ({ $0.contains("pav.") && $0.contains("(Ganto diagrama)") }, true)
    }
    let source = t.hasPrefix("[")
    t = norm(t.trimmingCharacters(in: CharacterSet(charactersIn: "()[];,. –")))
    func match(_ re: String) -> Bool { t.range(of: re, options: .regularExpression) != nil }
    if source { return ({ $0.hasPrefix("[\(t)] ") }, false) }   // „[1] Bikerent…“ (kitos žymės – žr. idKey)
    if match(#"^\d+ pried"#) { return ({ $0.hasPrefix(t + ". ") || $0 == t }, true) }
    if match(#"^\d+(\.\d+)+$"#) || match(#"^EKRANAS\d+$"#) { return ({ $0.hasPrefix(t + ". ") }, true) }
    if match(#"^\d+$"#) {   // „3 skyrius“ arba paveikslo ar lentelės numeris („5 pav.“, „5 lentelė.“)
        return ({ $0.hasPrefix(t + ". ") || $0.hasPrefix(t + " pav. ") || $0.hasPrefix(t + " lentelė. ") }, false)
    }
    if match(#"^(N?FR|PR) \d+(\.\d+)+$"#) {   // reikalavimo lentelės pirmoji eilutė: ID ir „Reikalavimo tipas: …“
        return ({ $0.hasPrefix(t + " Reikalavimo tipas") }, true)
    }
    if match(#"^TA\d+$"#) {
        let n = String(t.dropFirst(2))
        return ({ $0 == "Testavimo atvejo Nr. \(n)" || $0.hasPrefix("Testavimo atvejo Nr. \(n) ") }, true)   // TA lentelės viršus
    }
    if match(#"^(PA|DS|P|E)\d+$"#) { return ({ $0 == t || $0.hasPrefix(t + " ") }, false) }
    return nil
}

// lentelės eilutės ID (PA1, P1, DS1, E1) arba šaltinio žymė ([1]) iš nuorodos teksto – reguliarusis reiškinys
func idKey(_ raw: String) -> String? {
    let t = norm(raw.trimmingCharacters(in: CharacterSet(charactersIn: "()[];,. –\n")))
    if raw.trimmingCharacters(in: .whitespacesAndNewlines).hasPrefix("["), t.range(of: #"^\d+$"#, options: .regularExpression) != nil {
        return #"(?:^|(?<=\] ))\["# + t + #"\](?=\s)"#   // eilutės pradžioje arba po kitos žymės
    }
    return t.range(of: #"^(PA|DS|P|E)\d+$"#, options: .regularExpression) != nil ? #"(?<=^|\s)"# + t + #"(?=\s|$)"# : nil
}

// puslapių eilutės (normalizuotos) su jų vieta tekste – skaitoma vieną kartą
let pageLines: [[(String, NSRange)]] = (0..<doc.pageCount).map { j in
    var out: [(String, NSRange)] = []
    let ns = (doc.page(at: j)!.string ?? "") as NSString
    ns.enumerateSubstrings(in: NSRange(location: 0, length: ns.length), options: .byLines) { line, r, _, _ in
        if let line = line { out.append((norm(line), r)) }
    }
    return out
}

func lineBounds(_ j: Int, _ r: NSRange) -> CGRect? {
    let page = doc.page(at: j)!
    return page.selection(for: r).map { $0.bounds(for: page) }
}

// paskirties taškas puslapyje j eilutei r: 12 pt virš jos; paveikslo pavadinimui – paveikslo viršus
// (tarpas tarp ankstesnės teksto eilutės ir pavadinimo yra paveikslas; jei aukščiau teksto nėra – puslapio viršus)
func target(_ j: Int, _ r: NSRange, _ line: String, wordY: CGFloat?) -> CGFloat? {
    let top = doc.page(at: j)!.bounds(for: .mediaBox).maxY
    guard let b = lineBounds(j, r) else { return nil }
    if line.range(of: #"^\d+ lentelė\. "#, options: .regularExpression) != nil, let w = wordY, w > b.maxY {
        return min(w, top)   // lentelės viršų žino tik Word: pavadinimas yra po lentele
    }
    if line.range(of: #"^\d+ pav\. "#, options: .regularExpression) != nil {
        let above = pageLines[j].compactMap { lineBounds(j, $0.1) }.filter { $0.minY > b.maxY + 1 }.map { $0.minY }
        return min((above.min() ?? top) - 1, top)
    }
    return min(b.maxY + 12, top)
}

// atitinkančių eilučių paskirties taškai puslapyje j
func hits(_ j: Int, _ test: Test, wordY: CGFloat? = nil) -> [CGFloat] {
    pageLines[j].filter { test($0.0) }.compactMap { target(j, $0.1, $0.0, wordY: wordY) }
}

func go(_ a: PDFAnnotation, _ j: Int, _ y: CGFloat) {
    a.action = PDFActionGoTo(destination: PDFDestination(page: doc.page(at: j)!, at: CGPoint(x: 0, y: y)))
}

var fixed = 0, moved = 0, placed = 0, failed: [String] = []
for i in 0..<doc.pageCount {
    let page = doc.page(at: i)!
    for a in page.annotations where a.type == "Link" && a.url == nil {
        let raw = page.selection(for: a.bounds)?.string ?? ""
        let wd = a.destination ?? (a.action as? PDFActionGoTo)?.destination
        let k = wd?.page.map { doc.index(for: $0) }
        let wy: CGFloat? = wd.map { $0.point.y }.flatMap { $0 > 0 && $0 < 5000 ? $0 : nil }
        guard let (test, global) = rule(raw) else {
            if k == nil { failed.append("p\(i + 1) „\(norm(raw))“: nežinomas nuorodos tipas") }
            continue
        }
        var found: [(Int, CGFloat)] = []
        if global {   // vienintelė vieta dokumente
            for j in 0..<doc.pageCount where !tocPages.contains(j) { found += hits(j, test, wordY: j == k ? wy : nil).map { (j, $0) } }
            if found.count != 1, let k = k {   // keliose vietose, bet Word nurodė tinkamą puslapį – artimiausia Word taškui
                let ys = hits(k, test, wordY: wy)
                if let y = ys.min(by: { abs($0 - (wy ?? 0)) < abs($1 - (wy ?? 0)) }) { found = [(k, y)] }
            }
        } else if let k = k {   // artimiausias puslapis nuo Word nurodytojo
            for j in [k, k - 1, k + 1, k - 2, k + 2] where j >= 0 && j < doc.pageCount && !tocPages.contains(j) {
                if let y = hits(j, test, wordY: j == k ? wy : nil).first { found = [(j, y)]; break }
            }
            // PDFKit kartais sujungia visą lentelės stulpelį ar šaltinių žymes į vieną eilutę („Nr. PA1 PA2 … PA22“,
            // „[1] [2] … [11] Bikerent…“) – tada ieškoma paties ID kaip atskiro žodžio artimiausiame puslapyje
            if found.isEmpty, let key = idKey(raw), let re = try? NSRegularExpression(pattern: key, options: [.anchorsMatchLines]) {
                for j in [k, k - 1, k + 1, k - 2, k + 2] where j >= 0 && j < doc.pageCount && !tocPages.contains(j) {
                    let s = doc.page(at: j)?.string ?? ""
                    if let m = re.firstMatch(in: s, range: NSRange(location: 0, length: (s as NSString).length)),
                       let b = lineBounds(j, m.range) {
                        found = [(j, min(b.maxY + 12, doc.page(at: j)!.bounds(for: .mediaBox).maxY))]; break
                    }
                }
            }
        }
        guard found.count == 1 else {
            failed.append("p\(i + 1) „\(norm(raw))“ -> \(k.map { "p\($0 + 1)" } ?? "nėra"): rasta vietų \(found.count)")
            continue
        }
        let (j, y) = found[0]
        if k == j, let w = wy, abs(w - y) < 0.5 { continue }
        go(a, j, y)
        if k == nil { fixed += 1 } else if k != j { moved += 1 } else { placed += 1 }
    }
}
if !failed.isEmpty {
    FileHandle.standardError.write("KLAIDA: PDF nuorodos nepataisytos:\n  \(failed.joined(separator: "\n  "))\n".data(using: .utf8)!)
    exit(1)
}
if fixed + moved + placed > 0 {
    let tmp = URL(fileURLWithPath: path + ".tmp")
    guard doc.write(to: tmp) else { fatalError("KLAIDA: PDF neįrašytas") }
    _ = try FileManager.default.replaceItemAt(URL(fileURLWithPath: path), withItemAt: tmp)
}
print("PDF vidinės nuorodos: atkurta \(fixed), perkelta į tikrąjį puslapį \(moved), patikslinta vieta puslapyje \(placed)")
