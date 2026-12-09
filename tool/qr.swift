import AppKit
import CoreImage
import Vision

let args = CommandLine.arguments
let url = args[1]
let out = args[2]
let filter = CIFilter(name: "CIQRCodeGenerator")!
filter.setValue(url.data(using: .utf8), forKey: "inputMessage")
filter.setValue("M", forKey: "inputCorrectionLevel")
let image = filter.outputImage!.transformed(by: CGAffineTransform(scaleX: 12, y: 12))
let rep = NSCIImageRep(ciImage: image)
let ns = NSImage(size: rep.size)
ns.addRepresentation(rep)
let cg = CIContext().createCGImage(image, from: image.extent)!
let bitmap = NSBitmapImageRep(cgImage: cg)
try! bitmap.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: out))
let request = VNDetectBarcodesRequest()
try! VNImageRequestHandler(cgImage: cg).perform([request])
let read = request.results?.first?.payloadStringValue ?? "ništa"
print("\(out): \(read == url ? "pročitano isto" : "RAZLIKA: \(read)")")
