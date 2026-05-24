# Research: sources/gaming/wine/dlls/gdiplus/tests/matrix.c

Source group: `group-018859-fb5befa31c38`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/gdiplus/tests/image.c`

**Purpose**
- Large conformance suite for Wine `gdiplus` image behavior vs native GDI+.
- Covers bitmap creation/loading/saving, format conversion, palette/property metadata, animation frames, drawing/compositing, color adjustments, effects, and platform quirks.

**Important symbols/configuration**
- Helpers/macros: `expect`, `expectf`, `expect_guid`, `expect_rawformat`, `check_bitmap_bits`, `check_properties_*`, `color_match`.
- Runtime-resolved APIs: `pGdipBitmapGetHistogramSize`, `pGdipBitmapGetHistogram`, `pGdipImageSetAbort`, `pGdipInitializePalette`, effect APIs via `GetProcAddress`.
- Extensive embedded binary fixtures (`pngimage`, `gifimage`, `tiffimage`, `wmfimage`, animated GIF variants, crafted TIFF structs) to test parser/property edge cases.
- Uses `todo_wine` / `broken(...)` heavily to codify known native-version differences (XP/Win7/SP0 etc.).

**Dependencies**
- Win32/COM: `objbase.h`, `IStream`, `HGLOBAL`, resource/file APIs, GDI handles (`HBITMAP`, `HICON`, `HPALETTE`, `HDC`).
- GDI+ core: `gdiplus.h` image/graphics/metadata/effects APIs.
- Wine test framework: `wine/test.h` (`ok`, `trace`, `win_skip`, contexts).

**Integration role**
- Regression safety net for Wine’s `dlls/gdiplus` image pipeline.
- Encodes expected status codes, data layout (`Stride`, `Scan0`), pixel results, metadata/property semantics, frame behavior, and codec support.
- `START_TEST(image)` initializes GDI+, probes optional entry points, then runs broad API surface tests end-to-end.

**Risks / fragility points**
- Behavior is intentionally OS-version-sensitive; hardcoded expectations may need guarded updates when native baselines shift.
- Binary fixtures and handmade TIFF/PNG chunks are brittle but necessary; small byte changes can invalidate many assertions.
- LockBits/conversion tests rely on subtle memory semantics (`UserInputBuf`, converted buffers, uninitialized areas).
- Some tests are skipped/softened for unstable native behavior (crashes, legacy inconsistencies), which can mask regressions if overused.

**Study notes**
- Good map of practical GDI+ edge behavior: indexed palettes, alpha/PARGB conversion, multiframe GIF/TIFF lifecycle, property item typing inconsistencies.
- `load_image()` is a key helper for stream lifetime/refcount semantics and clone/dispose behavior.
- Property tests (`test_image_properties`, TIFF/GIF/PNG property blocks) are especially valuable for metadata compatibility work.

---

## `sources/gaming/wine/dlls/gdiplus/tests/matrix.c`

**Purpose**
- Focused unit suite for GDI+ matrix math semantics: construction, transform, translate/scale/shear, invertibility/inversion, identity checks, and `GdipCreateMatrix3`.

**Important symbols/configuration**
- Precision helpers: `compare_uint`, `compare_float` (ULP-style), `expectf`.
- Deterministic expected datasets: `transform_points[]` and fixed expected element arrays.
- Tests matrix order semantics (`MatrixOrderAppend` vs `MatrixOrderPrepend`) explicitly.

**Dependencies**
- GDI+: `gdiplus.h` matrix APIs.
- Win32 COM/GDI+ startup path (`GdiplusStartup`/`Shutdown`).
- Wine test harness (`wine/test.h`).

**Integration role**
- Validates foundational transform math used across graphics/image drawing paths.
- Acts as low-level correctness check that higher-level rendering code depends on.
- `START_TEST(matrix)` runs small, deterministic checks with clear expected element-wise outputs.

**Risks / fragility points**
- Floating-point sensitivity; code mitigates with tolerance/ULP comparisons.
- Some assertions use exact equality for expected matrix elements, so implementation changes in rounding paths could cause churn.
- `_controlfp_s` setup indicates dependence on FP exception handling environment.

**Study notes**
- `test_constructor3` clarifies a non-obvious API semantic: rectangle corners are mapped to provided 3 points.
- `test_invert` includes a tiny-scale matrix case (`0.0006`) to catch numeric stability issues.
- Compact file, good entry point for understanding GDI+ affine transform conventions before reading image rendering tests.

