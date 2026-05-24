# Research: sources/gaming/wine/dlls/evr/tests/rgb32frame.bmp

Source group: `group-018824-a9dc4ece2b7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/evr/tests/rgb32frame.bmp`

**Purpose**
- Binary test fixture image for EVR-related Wine tests.
- Likely used as a deterministic RGB32 input/reference frame for renderer, color, or pixel-path validation.

**Important symbols/configuration (file-level metadata)**
- BMP signature: `BM`.
- Pixel data offset: `54` bytes (`0x36`), standard BMP header + BITMAPINFOHEADER.
- DIB header size: `40` (`0x28`, BITMAPINFOHEADER).
- Dimensions: `96 x 96` pixels (`0x60 x 0x60`).
- Planes: `1`.
- Bit depth: `32 bpp` (RGB32-style storage).
- Compression: `BI_RGB` (uncompressed).
- Pixel payload size appears consistent with `96*96*4 = 36864` bytes (`0x9000`), file size `0x9036`.

**Dependencies**
- No code symbols inside this file (pure binary asset).
- Depends on test/runtime image loading logic in adjacent EVR test code (BMP decoding and byte-order interpretation).

**Integration role**
- Serves as stable on-disk input for automated tests.
- Helps verify pixel correctness across Wine EVR paths without requiring runtime-generated assets.

**Risks**
- Binary fixtures are hard to diff/review in code review.
- 32bpp channel interpretation differences (BGRA vs RGBA, alpha handling) can cause subtle test mismatches.
- BMP row orientation matters: positive height implies bottom-up storage, which can break comparisons if code assumes top-down.

**Study notes**
- Treat as a canonical fixture, not editable source.
- If tests fail on this asset, inspect loader assumptions first: stride, channel order, alpha semantics, and row origin.


