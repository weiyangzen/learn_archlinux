### `sources/desktop/kscreen/hdrcalibrator/graz.avif` (CHUNK: `chunk-72ac773040ff-00003-of-00006`)

**Purpose**
- This chunk is raw compressed binary data from an AVIF image asset, not source code.
- The file appears to be a calibration/test image used by KScreen’s HDR calibrator flow (inferred from path: `desktop/kscreen/hdrcalibrator/`).

**Important symbols/configuration**
- No program symbols are present in this chunk.
- File-level technical properties (from local probes):
  - MIME: `image/avif` (binary)
  - Size: `1,463,302 bytes`
  - Encoded with AV1 image codec
  - Resolution: `3840x2160` (4K)
  - Pixel format: `yuv444p10le` (10-bit, 4:4:4)
  - Color fields reported: `bt709`, transfer/primaries not explicitly tagged by probe output

**Dependencies**
- Runtime decode support for AVIF/AV1 in the image loading stack (Qt/image plugins/system codecs depending on build/runtime setup).
- GPU/display pipeline must handle the decoded bit depth and color conversion for accurate calibration display.

**Integration role**
- Serves as a static media dependency in HDR calibration UX/testing.
- Likely loaded by calibrator code as a reference scene/image to evaluate tone mapping, brightness, or color response.

**Risks**
- Color metadata ambiguity (`transfer`/`primaries` unknown in probe output) may cause platform-dependent interpretation.
- If AVIF decode plugin/support is missing, calibration UI may fail to render this asset.
- Large 4K 10-bit asset can increase memory/decode cost on low-end systems.
- Any silent recompression/re-export could alter visual reference fidelity and compromise calibration consistency.

**Study notes**
- For code-path research, inspect where this filename/path is referenced to confirm exact usage stage (preview, measurement, baseline target).
- Verify whether fallback assets exist for environments without AVIF support.
- If deterministic color behavior is required, document expected color space/transfer assumptions in calibrator docs/tests.
