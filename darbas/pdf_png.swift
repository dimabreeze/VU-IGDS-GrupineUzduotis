// PDF pirmasis puslapis -> PNG be baltų paraščių (statistinių ataskaitų pavyzdžiams ataskaitoje).
// Naudojimas: swiftc -O -o pdf_png pdf_png.swift && ./pdf_png <įvestis.pdf> <išvestis.png> [mastelis]
import AppKit
import PDFKit

let a = CommandLine.arguments
guard a.count >= 3, let doc = PDFDocument(url: URL(fileURLWithPath: a[1])), let page = doc.page(at: 0) else {
    FileHandle.standardError.write("naudojimas: pdf_png <įvestis.pdf> <išvestis.png> [mastelis]\n".data(using: .utf8)!)
    exit(1)
}
let s = CGFloat(a.count > 3 ? Double(a[3])! : 3)
let b = page.bounds(for: .mediaBox)
let w = Int(b.width * s), h = Int(b.height * s)
let rep = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: w, pixelsHigh: h, bitsPerSample: 8, samplesPerPixel: 4,
                           hasAlpha: true, isPlanar: false, colorSpaceName: .deviceRGB, bytesPerRow: 0, bitsPerPixel: 0)!
NSGraphicsContext.saveGraphicsState()
let ctx = NSGraphicsContext(bitmapImageRep: rep)!
NSGraphicsContext.current = ctx
ctx.cgContext.setFillColor(NSColor.white.cgColor)
ctx.cgContext.fill(CGRect(x: 0, y: 0, width: w, height: h))
ctx.cgContext.scaleBy(x: s, y: s)
page.draw(with: .mediaBox, to: ctx.cgContext)
NSGraphicsContext.restoreGraphicsState()

// turinio ribos (ne balti taškai), paliekama 10 pt paraštė
let data = rep.bitmapData!, bpr = rep.bytesPerRow
var minX = w, minY = h, maxX = 0, maxY = 0
for y in 0..<h {
    for x in 0..<w {
        let p = data + y * bpr + x * 4
        if p[0] < 245 || p[1] < 245 || p[2] < 245 {
            minX = min(minX, x); maxX = max(maxX, x); minY = min(minY, y); maxY = max(maxY, y)
        }
    }
}
let m = Int(10 * s)
let r = CGRect(x: max(0, minX - m), y: max(0, minY - m),
               width: min(w, maxX + m) - max(0, minX - m), height: min(h, maxY + m) - max(0, minY - m))
let out = NSBitmapImageRep(cgImage: rep.cgImage!.cropping(to: r)!)
try! out.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: a[2]))
