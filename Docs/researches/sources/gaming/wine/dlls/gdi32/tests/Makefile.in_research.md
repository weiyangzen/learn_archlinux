# Research: sources/gaming/wine/dlls/gdi32/tests/Makefile.in

Source group: `group-018845-40331b6281db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/gdi32/tests/Makefile.in`
- **Purpose:** Declares the `gdi32.dll` test module build inputs for Wine’s GDI32 test suite.
- **Important configuration:**  
  - `TESTDLL = gdi32.dll` ties tests to the GDI32 test DLL target.  
  - `IMPORTS = setupapi user32 gdi32 advapi32` defines runtime/imported DLL dependencies used by tests.  
  - `SOURCES` mixes C test files (`bitmap.c`, `brush.c`, `clipping.c`, `dc.c`, `dib.c`, etc.), a resource script (`resource.rc`), and font fixtures (`*.sfd`).
- **Integration role:** Central manifest controlling which test units and font data are compiled/packaged into this test binary.
- **Risks:** Adding/removing files here directly changes test coverage; missing fixture files (SFD fonts) can silently break specific font-dependent tests.
- **Study notes:** Use this first to map test surface area and identify non-code artifacts required by tests.

## `sources/gaming/wine/dlls/gdi32/tests/brush.c`
- **Purpose:** Validates GDI brush behavior across solid, hatch, pattern, DIB pattern, palette-aware brushes, brush origin APIs, and null brush semantics.
- **Important symbols/tests:**  
  - `test_solidbrush()`: stock-vs-created brush properties, post-delete handle behavior.  
  - `test_hatch_brush()`: valid/invalid hatch indices and `HS_API_MAX` boundary behavior.  
  - `test_pattern_brush()`: `CreatePatternBrush`, `CreateBrushIndirect`, DIB/DDB edge cases, deleted-source-bitmap lifetime semantics.  
  - `test_palette_brush()`: palette remapping effects under `PatBlt`.  
  - `test_brush_org()`: `SetBrushOrgEx` / `GetBrushOrgEx` / `FixBrushOrgEx` compatibility expectations.  
  - `test_null_brush()`: `BS_NULL` maps to stock `NULL_BRUSH`.
- **Dependencies:** `wingdi.h`, `winuser.h`, GDI object lifecycle APIs, global memory APIs (`GlobalAlloc/Lock/Flags`), Wine test macros (`ok`, `broken`).
- **Integration role:** Guards compatibility details many apps rely on (handle lifetime, palette behavior, unsupported style handling).
- **Risks:** Heavy dependence on historical Windows quirks (`broken(...)` branches, NT4/Win9x notes) can cause regressions if implementation “simplifies” semantics.
- **Study notes:** Focus on ownership/lifetime tests (brush survives deleted source bitmap) and style coercions (`BS_PATTERN8X8` -> `BS_PATTERN`) as high-value behavior contracts.

## `sources/gaming/wine/dlls/gdi32/tests/clipping.c`
- **Purpose:** Exercises clipping/region API correctness for window DCs, memory DCs, region creation, and polygon-region corner cases.
- **Important symbols/tests:**  
  - `test_GetRandomRgn()`: behavior for region types `1/2/3/SYSRGN`, with clip/meta regions and window movement.  
  - `verify_region()`: asserts `RGNDATAHEADER` structural correctness from `GetRegionData`.  
  - `test_ExtCreateRegion()`: invalid parameter paths, transform application (`XFORM`), and size constraints.  
  - `test_GetClipRgn()`: return semantics with/without clip regions and null params.  
  - `test_memory_dc_clipping()` / `test_window_dc_clipping()`: default clip extents, `ExtSelectClipRgn` mode behavior, `RectVisible` sanity.  
  - `test_CreatePolyPolygonRgn()`: degenerate polygons and overflow-resilience expectations.
- **Dependencies:** Window creation (`CreateWindowExA`), DC acquisition, region APIs, system metrics (multi-monitor/virtual screen behavior), Wine `todo_wine`/`broken`.
- **Integration role:** Defines expected clipping stack semantics used by drawing, invalidation, and region-combine logic across GDI backends.
- **Risks:** Environment-sensitive assertions (multi-monitor, obscured windows, legacy OS branches) can produce brittle failures if not normalized.
- **Study notes:** Track distinctions among clip/meta/system regions and `RGN_COPY` vs `RGN_DIFF`; these are frequent regression points.

## `sources/gaming/wine/dlls/gdi32/tests/dc.c`
- **Purpose:** Broad DC behavior conformance suite: state values, save/restore stack, creation/deletion semantics, device caps, printer/metafile interactions, bounds tracking, gamma ramps, clipping, and pixel APIs.
- **Important symbols/tests:**  
  - `test_dc_values()`: color attrs, text extra, invalid-handle errors, miter limit rules.  
  - `test_savedc()` / `test_savedc_2()`: save stack index semantics and clip-state restoration.  
  - `test_GdiConvertToDevmodeW()`: internal conversion API behavior and size bounds.  
  - `test_device_caps()`: core capability matrix validation across DC types (`OBJ_DC`, `OBJ_MEMDC`, `OBJ_METADC`, `OBJ_ENHMETADC`, printers).  
  - `create_printer_dc()` + printer tests: runtime discovery of default printer, PostScript escape support, output verification path (`print_something`).  
  - `test_boundsrect()`: DCB flags, map/layout transforms, object switching impact, wide-pen heuristics.  
  - `test_clip_box()`, `test_DeleteDC()`, `test_SetPixel()`: compatibility edge handling.
- **Dependencies:** `winspool.drv` dynamic loading, printer APIs, display enumeration, metafile APIs, system metrics, escape codes, and extensive GDI primitives.
- **Integration role:** Acts as a high-coverage regression net for DC state machine correctness across display, memory, metafile, and printer pipelines.
- **Risks:** Highly platform/environment dependent (printer availability, monitor topology, OS-version behavior, PostScript capability), so false positives are possible without guarded expectations.
- **Study notes:** Prioritize `test_device_caps()` and `test_boundsrect()` when debugging cross-DC discrepancies; they encode many subtle invariants.

## `sources/gaming/wine/dlls/gdi32/tests/dib.c`
- **Purpose:** Large pixel-accuracy regression suite for DIB/DDB rendering operations across formats, ROPs, brushes, clipping, blits, alpha blending, gradients, text rasterization, and flood fill.
- **Important symbols/configuration:**  
  - Massive golden vectors: `sha1_graphics_*` arrays and `graphics_bounds[]` define expected framebuffer hashes and bounds per test step/format.  
  - Global test cursor state: `current_sha1`, `current_bounds`, `dst_format`.  
  - Hashing path: `hash_dib()` via CryptoAPI (`CryptAcquireContextW`, `CryptCreateHash`, SHA1).  
  - Core driver: `draw_graphics()` executes many rendering scenarios; `draw_text()`/`draw_text_2()` validate glyph rendering parity (`ExtTextOut` vs manual `GetGlyphOutline`).  
  - Format sweep in `test_simple_graphics()`: 32/24/16/8/4/1 bpp, BI_RGB/BI_BITFIELDS variants, grayscale/palette variants, plus 1bpp DDB modes.
- **Dependencies:** GDI drawing APIs, DIB section creation, palette APIs, alpha blend/gradient APIs, CryptoAPI, and Wine test compatibility macros (`broken`, `todo_wine_if`).
- **Integration role:** This is a reference-quality oracle for rendering correctness; detects subtle rasterization changes via deterministic hashes rather than per-pixel inline assertions.
- **Risks:**  
  - Golden hashes are sensitive to rasterizer differences and legacy quirks; updates require careful cross-version validation.  
  - Some paths intentionally allow broken/todo results, so interpreting failures needs context.  
  - Hashing can be unavailable (`crypt_prov` path), causing skipped validation.
- **Study notes:** Start with helper flow (`reset_bits` -> draw op -> `compare_hash*` -> `compare_bounds`) to understand test progression; then isolate failures by `dst_format` and the labeled operation string passed to `compare_hash*`.

