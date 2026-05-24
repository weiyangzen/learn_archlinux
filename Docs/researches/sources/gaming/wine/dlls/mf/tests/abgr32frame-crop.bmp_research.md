# Research: sources/gaming/wine/dlls/mf/tests/abgr32frame-crop.bmp

Source group: `group-019001-bca7764ef60c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/mf/tests/Makefile.in`

- **Purpose**
  - Defines the Wine test DLL target for `mf` tests (`TESTDLL = mf.dll`) and the test source set.
- **Important symbols/configuration**
  - `TESTDLL`: test module name.
  - `IMPORTS`: links test binary against Media Foundation and related COM/multimedia stacks (`mf`, `mfplat`, `dmoguids`, `mfuuid`, `strmiids`, `uuid`, `wmcodecdspuuid`, `ole32`, `user32`, `propsys`, `msdmo`, `d3d9`, `d3d11`, `dxva2`, `msvfw32`, `oleaut32`).
  - `SOURCES`: `mf.c`, `resource.rc`, `topology.c`, `transform.c`.
- **Dependencies**
  - Heavy dependency on MF APIs, GUID libraries, COM/automation, DMO, and D3D/DXVA paths.
- **Integration role**
  - Build glue that assembles the MF test suite and enables codec/topology/transform test cases to resolve required symbols.
- **Risks**
  - Missing import or platform-specific symbol drift can cause link-time failures.
  - Broad import surface increases sensitivity to partial API implementations.
- **Study notes**
  - Start by mapping which source file uses which import to identify minimal required linkage and brittle areas.

---

## `sources/gaming/wine/dlls/mf/tests/aacdecdata.bin`

- **Purpose**
  - Binary test fixture for AAC **decode** paths in MF tests.
- **Important symbols/configuration**
  - No textual symbols; opaque payload. Content appears to include long zero-prefixed regions followed by compressed bitstream data.
- **Dependencies**
  - Consumed by test code (likely in `mf.c` / `transform.c`) that feeds decoder MFTs.
- **Integration role**
  - Provides deterministic input for decoder behavior/validation regressions.
- **Risks**
  - Opaque fixture format is hard to audit; accidental corruption is easy and hard to review.
  - Decoder output may vary across implementations if tests rely on exact bit-level behavior without tolerance rules.
- **Study notes**
  - Locate fixture-loading code and assertions (exact output vs tolerance).
  - Record expected codec framing assumptions (ADTS/raw/packetized) from code, not from file bytes alone.

---

## `sources/gaming/wine/dlls/mf/tests/aacencdata.bin`

- **Purpose**
  - Binary reference fixture for AAC **encode** tests.
- **Important symbols/configuration**
  - Opaque binary; shows repeated structured segments, suggesting packet/frame-based encoded output snapshots.
- **Dependencies**
  - Used by encoder MFT tests to compare produced output against known-good data.
- **Integration role**
  - Regression oracle for encoder determinism and transform pipeline correctness.
- **Risks**
  - Encoder outputs can differ by implementation/version; strict byte-for-byte checks may be brittle.
  - Fixture updates require coordinated test expectation updates and clear provenance.
- **Study notes**
  - Verify whether tests compare full bitstream, frame headers, or decoded equivalence.
  - Check if timestamps/config metadata are normalized before comparison.

---

## `sources/gaming/wine/dlls/mf/tests/abgr32frame-crop.bmp`

- **Purpose**
  - Image fixture for frame/crop tests using ABGR32 pixel data.
- **Important symbols/configuration**
  - BMP header indicates uncompressed 32-bit bitmap (`BITMAPINFOHEADER`-style layout, `bpp=32`), with width/height encoded in header (appears `0x52 x 0x54` from snippet).
- **Dependencies**
  - Used by video/frame transform tests (likely crop/conversion assertions).
- **Integration role**
  - Stable visual/pixel input for validating crop region behavior and channel ordering.
- **Risks**
  - Channel-order confusion (ABGR/BGRA/RGBA) can produce false failures.
  - BMP row/origin conventions (top-down vs bottom-up) can silently break crop assertions.
- **Study notes**
  - Confirm how loader interprets orientation and channel mapping in test code.
  - Extract and document expected crop rectangle and expected output checksum/pixels.

---

## `sources/gaming/wine/dlls/mf/tests/audioconvdata.bin`

- **Purpose**
  - Audio conversion fixture, likely PCM sample data for format conversion/resampling/channel tests.
- **Important symbols/configuration**
  - Byte pattern strongly resembles little-endian signed sample sequences with repeated L/R values (possible stereo mirrored waveform).
- **Dependencies**
  - Consumed by MF audio transform tests (sample conversion pipeline).
- **Integration role**
  - Deterministic source/expected data for validating audio transform correctness.
- **Risks**
  - Endianness, sample-width, and channel-layout mismatches can invalidate comparisons.
  - If test tolerance is too strict, backend numeric differences can fail otherwise-correct outputs.
- **Study notes**
  - Identify exact declared format in code (sample rate, bits per sample, channels, frame count).
  - Check whether comparisons are exact integer match or tolerance-based per sample.

