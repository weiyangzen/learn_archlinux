# Research: sources/desktop/qtbase/tests/manual/ios_assets/AssetsXcode13.0.xcassets/Face.imageset/Contents.json

Source group: `group-017206-738d2c7f1eb7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/ios_assets/AssetsXcode13.0.xcassets/Face.imageset/Contents.json`

**Purpose**
- Declares an Xcode asset catalog image set (`Face.imageset`) for iOS manual asset testing in Qt (`qtbase/tests/manual/ios_assets`).

**Important symbols/configuration**
- `images[]` maps scale factors to files:
  - `1x` → `Face-16.png`
  - `2x` → `Face-32.png`
  - `3x` → `Face-48.png`
- `idiom: "universal"` means not device-family-specific.
- `info.author: "xcode"`, `info.version: 1` follows standard `.xcassets` schema.

**Dependencies**
- Depends on the three PNG files existing with exact filenames.
- Consumed by Apple/Xcode asset catalog tooling (and likely Qt iOS packaging path during manual tests).

**Integration role**
- Provides deterministic test fixture data to validate iOS asset handling (scale resolution selection and bundle inclusion).

**Risks**
- Filename/scale mismatch breaks runtime asset lookup.
- Missing `2x/3x` variants can cause blurry scaling on high-density displays.
- Schema drift (unexpected keys) may fail older tooling.

**Study notes**
- This is config-only metadata; behavior is entirely in external tooling (Xcode/Qt iOS deploy path), not in this file itself.

---

### `sources/desktop/qtbase/tests/manual/ios_assets/AssetsXcode13.0.xcassets/Face.imageset/Face-16.png`

**Purpose**
- Bitmap payload for the `1x` `Face` asset variant.

**Important symbols/configuration**
- PNG header indicates `16x16` dimensions (`IHDR`).
- Appears to be 8-bit, non-indexed PNG encoding (from IHDR bytes); exact visual content not readable from text dump.

**Dependencies**
- Referenced by `Contents.json` as `Face-16.png`.

**Integration role**
- Baseline-resolution asset used when `1x` scale is selected.

**Risks**
- Corruption or wrong dimensions would invalidate scale mapping fidelity.
- If this file differs stylistically from other scales, visual inconsistency may appear.

**Study notes**
- Binary-only fixture; meaningful review is via image inspection tooling rather than source diff text.

---

### `sources/desktop/qtbase/tests/manual/ios_assets/AssetsXcode13.0.xcassets/Face.imageset/Face-32.png`

**Purpose**
- Bitmap payload for the `2x` `Face` asset variant.

**Important symbols/configuration**
- PNG header indicates `32x32` dimensions.
- Encoded as standard PNG; text dump confirms valid `IHDR/IDAT/IEND` chunk structure.

**Dependencies**
- Referenced by `Contents.json` as `Face-32.png`.

**Integration role**
- Retina-class (`2x`) variant for density-aware asset selection.

**Risks**
- Incorrect dimension or accidental replacement could make `2x` path silently render incorrectly.
- Compression/content differences vs `1x/3x` may expose scaling artifacts in manual tests.

**Study notes**
- Best validated with checksum + rendered comparison against `1x`/`3x` for consistency.

---

### `sources/desktop/qtbase/tests/manual/ios_assets/AssetsXcode13.0.xcassets/Face.imageset/Face-48.png`

**Purpose**
- Bitmap payload for the `3x` `Face` asset variant.

**Important symbols/configuration**
- PNG header indicates `48x48` dimensions.
- Valid PNG chunk sequence present (`IHDR`, `IDAT`, `IEND`).

**Dependencies**
- Referenced by `Contents.json` as `Face-48.png`.

**Integration role**
- High-density (`3x`) asset variant for modern iOS displays.

**Risks**
- Any mismatch with declared `3x` mapping in `Contents.json` impacts high-DPI correctness.
- If artwork is not proportionally aligned with lower scales, manual visual tests may fail subjectively.

**Study notes**
- This fixture set is intentionally simple: 16/32/48 aligns exactly with `1x/2x/3x`, useful for quick sanity checks of asset resolution routing.

