# Research: sources/desktop/qtbase/tests/auto/tools/rcc/data/images/images/circle.png

Source group: `group-016649-9bb95a85c7a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/tools/rcc/data/images/images/circle.png`

- **Purpose**: Binary test fixture image under Qt `rcc` auto-test data (`tools/rcc/data/images`).
- **Important symbols/configuration**:
  - PNG signature present.
  - `IHDR`: `32x32`, bit depth `8`, color type `6` (RGBA), non-interlaced.
  - `IDAT` + `IEND`; no `PLTE` (expected for truecolor+alpha PNG).
  - File size: `165` bytes.
- **Dependencies**:
  - Consumed as a raw binary asset by Qt resource tooling/tests (`rcc` path context).
  - Indirectly depends on PNG format correctness for any image decode/validation steps in tests.
- **Integration role**:
  - Provides an alpha-capable PNG variant to pair with other fixtures and exercise resource packaging/loading with different PNG encodings.
- **Risks**:
  - Re-saving via image tools may change chunk layout/compression and break byte-sensitive expectations.
  - Text-mode handling or content filters would corrupt fixture integrity.
- **Study notes**:
  - Minimal chunk set (`IHDR/IDAT/IEND`) makes it a compact “plain RGBA PNG” baseline fixture.

### `sources/desktop/qtbase/tests/auto/tools/rcc/data/images/images/square.png`

- **Purpose**: Binary test fixture image in the same `rcc` image fixture set.
- **Important symbols/configuration**:
  - PNG signature present.
  - `IHDR`: `32x32`, bit depth `1`, color type `3` (indexed-color palette), non-interlaced.
  - Has `PLTE` chunk (required for indexed PNG), then `IDAT`, `IEND`.
  - File size: `94` bytes.
- **Dependencies**:
  - Used as binary resource input for Qt `rcc` tests.
  - Format-valid indexed PNG behavior matters if tests decode or inspect resulting resource payloads.
- **Integration role**:
  - Complements `circle.png` by covering palette/indexed PNG encoding, broadening fixture format diversity in resource tests.
- **Risks**:
  - Palette or bit-depth changes from editor export can silently alter semantics while keeping filename stable.
  - Any normalization pass that rewrites PNG chunks can invalidate expected fixture bytes.
- **Study notes**:
  - Very small indexed PNG fixture is useful for testing compact binary resource embedding and non-RGBA image handling.

