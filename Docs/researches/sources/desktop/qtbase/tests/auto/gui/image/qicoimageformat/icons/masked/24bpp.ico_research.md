# Research: sources/desktop/qtbase/tests/auto/gui/image/qicoimageformat/icons/masked/24bpp.ico

Source group: `group-016120-2b7fc7473369`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/gui/image/qicoimageformat/icons/masked/24bpp.ico`
- **Purpose**: ICO test fixture for Qt’s `qicoimageformat` tests, specifically a **masked** icon variant at **24bpp**.
- **Important symbols/configuration (from binary header shape)**:
  - ICO container (`ICONDIR`) with a single image entry.
  - Entry indicates **64x64** icon.
  - DIB/BMP payload uses **24-bit** color depth (no native alpha channel), so transparency is expected to rely on the **AND mask**.
- **Dependencies**:
  - Consumed by Qt image loading code in `qtbase/tests/auto/gui/image/qicoimageformat`.
  - Semantics depend on ICO+DIB parsing and mask application behavior in the ICO plugin.
- **Integration role**:
  - Baseline fixture to verify masked transparency handling for non-alpha ICO payloads.
- **Risks**:
  - Easy to break by accidental binary edits or text-mode conversion.
  - 24bpp+mask behavior can regress if loader prioritizes/ignores mask incorrectly.
- **Study notes**:
  - Best validated by decoding with an ICO-aware tool and checking XOR/AND planes separately.
  - Compare rendered output against the companion PNG fixture.

### `sources/desktop/qtbase/tests/auto/gui/image/qicoimageformat/icons/masked/24bpp.png`
- **Purpose**: PNG reference fixture corresponding to the masked 24bpp ICO case.
- **Important symbols/configuration (visible chunks)**:
  - `IHDR`: **64x64**, color type 6 (RGBA), 8-bit channels.
  - Color metadata chunks present: `gAMA`, `sRGB`, `cHRM`.
  - Standard compressed image data in `IDAT`, terminates with `IEND`.
- **Dependencies**:
  - PNG decoder path in Qt (used as expected/ground-truth image in tests).
- **Integration role**:
  - Provides a stable reference rendering target for comparison against ICO decode results.
- **Risks**:
  - Re-exporting PNG can alter gamma/chromatic chunks and cause subtle pixel diffs.
- **Study notes**:
  - If tests are pixel-exact, color-management chunks may affect cross-platform outcomes.

### `sources/desktop/qtbase/tests/auto/gui/image/qicoimageformat/icons/masked/32bpp.ico`
- **Purpose**: ICO test fixture for masked icon behavior at **32bpp**.
- **Important symbols/configuration (from header pattern)**:
  - Single-entry ICO, **64x64**.
  - DIB payload indicates **32-bit** pixel format (likely BGRA).
  - In masked test context, interaction between per-pixel alpha and ICO mask is the key behavior under test.
- **Dependencies**:
  - Qt ICO loader path handling 32bpp DIBs and transparency composition rules.
- **Integration role**:
  - Complements 24bpp case to ensure Qt handles higher-bit-depth ICO transparency correctly.
- **Risks**:
  - Ambiguity between alpha-channel usage and AND-mask precedence can cause regressions.
  - Binary fixture drift can silently invalidate expected test semantics.
- **Study notes**:
  - Useful to inspect decoded alpha map and compare with PNG counterpart.

### `sources/desktop/qtbase/tests/auto/gui/image/qicoimageformat/icons/masked/32bpp.png`
- **Purpose**: PNG reference for the 32bpp masked ICO fixture.
- **Important symbols/configuration (visible chunks)**:
  - `IHDR`: **64x64**, RGBA (8-bit/channel).
  - Includes `gAMA`, `sRGB`, `cHRM`, `IDAT`, `IEND`.
- **Dependencies**:
  - Qt PNG read path used as comparison baseline in test assertions.
- **Integration role**:
  - Expected-image counterpart for validating 32bpp ICO decode correctness.
- **Risks**:
  - Any metadata or compression-level changes can alter bytes/pixels used by regression tests.
- **Study notes**:
  - For debugging, compare channel-wise diffs (RGB vs alpha) against ICO-decoded output to isolate mask/alpha bugs.

