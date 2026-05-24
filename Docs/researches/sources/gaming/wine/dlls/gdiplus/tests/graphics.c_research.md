# Research: sources/gaming/wine/dlls/gdiplus/tests/graphics.c

Source group: `group-018857-de6c96f5a50e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/gdiplus/tests/graphics.c`

**Purpose**
- Large Wine conformance test suite for GDI+ `GpGraphics` behavior.
- Encodes Windows-compatible expectations for status codes, transforms, clipping, text measurement, DC interop, containers/save-restore, bitmap semantics, and unit conversions.

**Important Symbols / Configuration**
- `expect`, `expectf`, `expectf_`: assertion helpers for exact/float checks.
- Unit conversion helpers: `units_to_pixels`, `pixels_to_units`, `units_scale`.
- Test fixture helper: `create_graphics(res_x, res_y, unit, scale, &image)` builds bitmap-backed graphics with controlled DPI/page settings.
- State tracking helpers: `log_state`, `check_no_duplicates` for `GraphicsState` uniqueness checks.
- Optional API binding: `pGdipGraphicsSetAbort` resolved via `GetProcAddress`.
- Entry point `START_TEST(graphics)`:
  - sets FP control flags (`_controlfp_s`) to catch FP issues,
  - creates a real window (`hwnd`) and starts GDI+,
  - runs many targeted test functions in fixed order,
  - shuts down GDI+ and destroys window.

**Dependencies**
- Win32/GDI/GDI+ headers and APIs: `objbase.h`, `gdiplus.h`, `winspool.h`, many `Gdip*` and GDI calls.
- Wine test framework: `wine/test.h`, `ok`, `todo_wine`, `broken`, `skip`, `win_skip`.
- External environment dependencies:
  - fonts (`Arial`, `Tahoma`) for text tests,
  - default printer availability for printer-DC tests,
  - interactive mode gate (`winetest_interactive`) for visual text rendering branch.

**Integration Role**
- Acts as executable behavioral spec for Wine’s `gdiplus` graphics implementation.
- Covers both success and failure contracts (e.g., `InvalidParameter`, `ObjectBusy`, `OutOfMemory`, `NotImplemented`) and documents Windows-version quirks via `broken(...)` / `todo_wine`.
- Protects regressions in high-risk interop boundaries: GDI↔GDI+, clip regions, transform math, page unit scaling, bitmap memory/DC behavior.

**Risks / Fragility**
- Platform variance is explicit: multiple assertions differ across Windows versions (especially pre-Win7), so interpretation requires context.
- Some APIs are intentionally *not* tested with certain invalid inputs due to native hangs (notably `GdipFillClosedCurveI/2I` with `points == NULL`).
- Font/printer dependent tests may skip or behave differently in constrained CI.
- Precision-sensitive float comparisons can be brittle if implementation rounding changes.
- Very broad scope means failures can be hard to localize without grouping by test function theme.

**Study Notes**
- `GdipGetDC` puts graphics in busy mode; most `Gdip*` operations must return `ObjectBusy` until `GdipReleaseDC`.
- Container/save semantics are subtle:
  - `SaveGraphics` and `BeginContainer` share stack behavior but are not interchangeable restore/end tokens.
  - restoring older state invalidates newer states on same graphics.
- Clip and transform behavior is deeply exercised:
  - world/page transforms affect clip bounds and region HRGN conversion in nontrivial ways.
  - GDI viewport/window origin changes are tested against GDI+ expectations.
- Text measurement tests encode practical rules:
  - measured string bounds include extra margins (roughly width margin ~`font_size/6`, height margin related terms),
  - alignment/wrap/no-wrap and character-range regions have distinct behavior.
- Interop tests show GDI and GDI+ transform states can remain logically separate across `GetDC`/`ReleaseDC`.
- Printer DC test captures special rule: `UnitDisplay` behaves as `1/100 inch` for printer-based graphics.
- Bitmap stride tests define accepted/invalid stride and scan0 combinations for `GdipCreateBitmapFromScan0`.

