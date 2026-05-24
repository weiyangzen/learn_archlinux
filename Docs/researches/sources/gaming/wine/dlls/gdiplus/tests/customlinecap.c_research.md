# Research: sources/gaming/wine/dlls/gdiplus/tests/customlinecap.c

Source group: `group-018856-10fbd52ca8da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/gdiplus/tests/Makefile.in`
- **Purpose:** Declares the `gdiplus.dll` Wine test module build inputs for GDI+ unit tests.
- **Important symbols/config:**
  - `TESTDLL = gdiplus.dll`
  - `IMPORTS = gdiplus ole32 user32 gdi32` (runtime/link dependencies for COM/windowing/graphics)
  - `SOURCES` lists all test translation units plus `resource.rc` and embedded font resources (`wine_longname.sfd`, `wine_testfont0.sfd`).
- **Dependencies:** Wine test harness build system, GDI+/Win32 libs, resource compiler path.
- **Integration role:** Central manifest that determines which GDI+ test areas are compiled and executed for this test DLL.
- **Risks:** Missing/renamed source or resource entries silently drop coverage or break build; dependency set implies tests assume GUI/graphics stack availability.
- **Study notes:** Use this file as the coverage index before diving into individual test `.c` files.

---

### FILE: `sources/gaming/wine/dlls/gdiplus/tests/brush.c`
- **Purpose:** Broad conformance/regression suite for GDI+ brush behavior: solid, hatch, line gradient, path gradient, texture brush, transform math, wrap modes, rendering origin, and pixel-pattern validation.
- **Important symbols/config:**
  - Helpers: `expect`, `expectf`, `COLORREF2ARGB`, external `color_match`.
  - Global test window handle `hwnd`; `START_TEST(brush)` creates a real window and starts/shuts down GDI+.
  - Extensive API coverage: `GdipCreate*Brush`, `GdipGet/Set*Transform`, blend/preset-blend count and arrays, surround colors, hatch styles, rendering origin, etc.
  - Uses fixed expected matrices/pixels and `memcmp` on output buffers for deterministic checks (e.g., texture 180° rotation validation).
- **Dependencies:** `gdiplus.h`, COM/Win32 (`objbase.h`, HDC/HBITMAP/streams/resources), Wine `wine/test.h`, floating-point behavior (`_controlfp_s`).
- **Integration role:** High-value behavioral spec for brush subsystem in Wine’s `gdiplus`; catches API contract mismatches (status codes, transforms, defaults) and rendering mismatches.
- **Risks:**
  - Platform/font/renderer sensitivity: some assertions are `todo_wine`, some tests disabled via `if(0)` due to native crashes/visual checks.
  - Tight float tolerances and matrix expectations can be fragile across FP implementations.
  - Requires GUI/DC operations; headless or nonstandard display setups may affect reliability.
- **Study notes:** Start with grouped test functions (`test_transform`, `test_gradientgetrect`, `test_hatchBrushStyles`, `test_renderingOrigin`) since they encode most geometry and raster semantics.

---

### FILE: `sources/gaming/wine/dlls/gdiplus/tests/customlinecap.c`
- **Purpose:** Validates custom line cap and adjustable arrow cap semantics, including constructor/destructor behavior, parameter validation, and mutable properties.
- **Important symbols/config:**
  - Helpers: `expect`, `expectf`, plus `compare_float`/ULP-based comparison utilities.
  - Key APIs tested: `GdipCreateCustomLineCap`, `GdipDeleteCustomLineCap`, stroke join/caps, base inset, width scale, `GdipCreateAdjustableArrowCap`, cap type queries.
  - Includes edge-case around far-away cap geometry returning `NotImplemented` (`todo_wine`).
- **Dependencies:** GDI+ path creation/manipulation, Wine test macros, standard integer limits for float ULP comparison.
- **Integration role:** Defines expected object-model behavior for cap-related GDI+ APIs, including default values and accepted/rejected enum combinations.
- **Risks:**
  - Some expectations are intentionally marked `todo_wine`, indicating known divergence.
  - Float equality macros (`expectf` uses exact compare) can be brittle if implementation changes representation.
- **Study notes:** Read `test_create_adjustable_cap` and `test_captype` for default-state invariants and type identity guarantees.

---

### FILE: `sources/gaming/wine/dlls/gdiplus/tests/font.c`
- **Purpose:** Comprehensive tests for GDI+ font creation, substitution, metrics, collections, logfont interop, transforms, and private font loading (file and memory).
- **Important symbols/config:**
  - Resource helpers: `load_resource`, `create_testfontfile`, `DELETE_FONTFILE` for embedded test fonts.
  - Metrics comparison framework: `struct font_metrics`, `gdi_get_font_metrics`, `gdip_get_font_metrics`, `cmp_font_metrics`.
  - Major coverage areas: family discovery, generic families, clone semantics, charset behavior, `GdipGetLogFont*`, unit conversions (`UnitPoint/Inch/Document/Millimeter`), transform effects on `LOGFONT`, private collection APIs.
  - Startup enables FP exceptions (except inexact) via `_controlfp_s`.
- **Dependencies:** Installed system fonts (notably Tahoma/Times New Roman/Symbol fonts), GDI APIs (`EnumFontFamiliesExW`, `GetOutlineTextMetricsW`), resource fonts in test DLL.
- **Integration role:** Serves as compatibility contract between Wine GDI+ font layer and native GDI behavior; validates both API return codes and numerical metric equivalence.
- **Risks:**
  - Environment-dependent expectations (font availability, fallback behavior, OS-version differences); includes `skip`, `todo_wine`, and `broken(...)` guards.
  - Hardcoded metric constants can fail with different font versions/substitutions.
  - Transform-related text measurement assertions include several known Wine gaps (`todo_wine`).
- **Study notes:** For debugging regressions, prioritize `test_font_metrics`, `test_font_transform`, and `test_font_substitution`; these expose most cross-layer inconsistencies quickly.

