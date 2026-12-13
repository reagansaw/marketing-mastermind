// 脸被东西挡住（拿书挡脸）时找头：Vision 人像分割 → 人形最上面那一条（头顶往下 band 像素）的中心
// 用法：headtrack <in.mp4> <out.json> [每几格取一次=3] [band=0.11 画面高]
// 输出 {"step":3,"x":[...],"y":[...],"top":[...]}（像素；y = band 中间）
import Foundation; import AVFoundation; import Vision; import CoreImage
let a = CommandLine.arguments
let step = a.count > 3 ? Int(a[3])! : 3
let bandK = a.count > 4 ? Double(a[4])! : 0.11
let asset = AVURLAsset(url: URL(fileURLWithPath: a[1]))
let track = asset.tracks(withMediaType: .video)[0]
let W = Double(track.naturalSize.width), H = Double(track.naturalSize.height)
let reader = try! AVAssetReader(asset: asset)
let ro = AVAssetReaderTrackOutput(track: track, outputSettings: [kCVPixelBufferPixelFormatTypeKey as String: kCVPixelFormatType_32BGRA])
reader.add(ro); reader.startReading()
var xs = [Double](), ys = [Double](), tops = [Double](), i = 0
var lx = W / 2, ly = H / 3, lt = H / 4
while let sb = ro.copyNextSampleBuffer() {
  defer { i += 1 }
  if i % step != 0 { continue }
  guard let pb = CMSampleBufferGetImageBuffer(sb) else { continue }
  let req = VNGeneratePersonSegmentationRequest(); req.qualityLevel = .balanced
  req.outputPixelFormat = kCVPixelFormatType_OneComponent8
  try? VNImageRequestHandler(cvPixelBuffer: pb).perform([req])
  if let m = req.results?.first?.pixelBuffer {
    CVPixelBufferLockBaseAddress(m, .readOnly)
    let mw = CVPixelBufferGetWidth(m), mh = CVPixelBufferGetHeight(m), rb = CVPixelBufferGetBytesPerRow(m)
    let p = CVPixelBufferGetBaseAddress(m)!.assumingMemoryBound(to: UInt8.self)
    var top = -1
    for y in 0..<mh { var c = 0; for x in 0..<mw where p[y * rb + x] > 128 { c += 1 }; if c > mw / 40 { top = y; break } }
    if top >= 0 {
      let band = Int(bandK * Double(mh)); var sx = 0.0, n = 0.0
      for y in top..<min(mh, top + band) { for x in 0..<mw where p[y * rb + x] > 128 { sx += Double(x); n += 1 } }
      if n > 0 { lx = sx / n / Double(mw) * W; lt = Double(top) / Double(mh) * H; ly = lt + bandK * H / 2 }
    }
    CVPixelBufferUnlockBaseAddress(m, .readOnly)
  }
  xs.append(lx); ys.append(ly); tops.append(lt)
}
let o: [String: Any] = ["step": step, "x": xs, "y": ys, "top": tops]
try! JSONSerialization.data(withJSONObject: o).write(to: URL(fileURLWithPath: a[2]))
print("samples \(xs.count) step \(step)")
