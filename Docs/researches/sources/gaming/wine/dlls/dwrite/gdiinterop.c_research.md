# Research: sources/gaming/wine/dlls/dwrite/gdiinterop.c

Source group: `group-018803-c6d3605f94f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/dwrite/format.c`

- **Purpose:** Implements Wine’s `IDWriteTextFormat`/`IDWriteTextFormat1/2/3` COM object and related state mutation/validation helpers, plus an `IDWriteInlineObject` trimming-sign implementation (ellipsis layout).
- **Important symbols/config:**
  - `struct dwrite_textformat` state is managed via helper setters like `format_set_textalignment`, `format_set_linespacing`, `format_set_trimming`, `format_set_font_axisvalues`.
  - COM lifecycle: `dwritetextformat_QueryInterface/AddRef/Release`, vtable `dwritetextformatvtbl`.
  - Constructors: `create_text_format()` and `create_trimmingsign()`.
  - Trimming sign object: `struct dwrite_trimmingsign`, vtable `dwritetrimmingsignvtbl`.
- **Dependencies:** `dwrite_private.h`, DirectWrite COM interfaces (`IDWrite*`), Wine debug macros, C runtime allocation/string helpers.
- **Integration role:** Core formatting object used by layout/shaping paths; trimming sign inline object is consumed when text trimming is configured.
- **Risks/edge cases:**
  - `create_text_format()` does not check `wcsdup()` failures before later string operations (`wcslwr`), so low-memory paths may be fragile.
  - Several getters/setters assume valid non-NULL output/input pointers per COM contract; caller misuse may crash.
  - `SetAutomaticFontAxes` stores flags without validation.
- **Study notes:**
  - Direction conflict handling is in `create_trimmingsign()` (horizontal/horizontal and vertical/vertical combinations rejected with `DWRITE_E_FLOWDIRECTIONCONFLICTS`).
  - Locale is forcibly lowercased at creation; layout inherits normalized locale.

## FILE: `sources/gaming/wine/dlls/dwrite/freetype.c`

- **Purpose:** Unix-side FreeType bridge for Wine DWrite: loads FreeType dynamically, owns face objects, and serves glyph metrics/outline/bbox/bitmap/advance queries through `unixlib` call entries.
- **Important symbols/config:**
  - Build/runtime gating: `#ifdef SONAME_LIBFREETYPE`, `dlopen()`/`dlsym()` function pointer table (`pFT_*`).
  - Entry table: `__wine_unix_call_funcs[]` (and WOW64 variant `__wine_unix_call_wow64_funcs[]`).
  - Core operations: `create_font_object`, `get_design_glyph_metrics`, `get_glyph_outline`, `get_glyph_bbox`, `get_glyph_bitmap`, `get_glyph_advance`.
  - Outline decomposition pipeline: `decompose_*` callbacks + `decompose_outline()` converting FT outline data into `dwrite_outline` tags/points.
  - Simulation transforms: oblique/bold via `get_glyph_transform()`, `embolden_glyph_outline()`.
- **Dependencies:** FreeType headers/APIs, `dlfcn`, Wine `unixlib.h`, `dwrite_private.h`, NT status conventions.
- **Integration role:** Back-end rasterization/geometry provider for DWrite on Unix; Windows-side DWrite code issues indexed unix calls into this module.
- **Risks/edge cases:**
  - If `SONAME_LIBFREETYPE` is unavailable, all calls return `STATUS_NOT_IMPLEMENTED` (feature hard fallback).
  - Some functions return success even when glyph load/decompose internally fails, potentially masking degraded output.
  - Bitmap extraction paths support outline/bitmap glyph formats; other FT glyph formats fall into `FIXME`/not-implemented behavior.
- **Study notes:**
  - Coordinate handling includes Y-axis flip for DWrite-style geometry/rect outputs.
  - For outline sizing, a “count-only” mode intentionally overestimates buffer requirements before actual fill.

## FILE: `sources/gaming/wine/dlls/dwrite/gdiinterop.c`

- **Purpose:** Implements DWrite↔GDI interop (`IDWriteGdiInterop1`) and bitmap render target drawing (`IDWriteBitmapRenderTarget1`) including glyph run rasterization/blitting into a DIB-backed memory DC.
- **Important symbols/config:**
  - Main objects: `struct gdiinterop`, `struct rendertarget`, `struct memresource_stream`.
  - Vtables: `gdiinteropvtbl`, `rendertargetvtbl`, `rendertargetsinkvtbl`, `memresourcestreamvtbl`, `memresourceloadervtbl`.
  - Render flow: `rendertarget_DrawGlyphRun()` chooses outline vs texture path, uses `IDWriteGlyphRunAnalysis`, then `blit_8`/`blit_subpixel_888`.
  - Custom font loader path for HDC-selected fonts via undocumented GDI exports:
    `GetFontRealizationInfo`, `GetFontFileInfo`, `GetFontFileData`.
- **Dependencies:** GDI (`HDC`, DIB sections, paths, transforms), DirectWrite COM interfaces, Wine helper functions from `dwrite_private.h`.
- **Integration role:** Provides Win32-compatible interop APIs used by apps that bridge LOGFONT/HDC workflows with DirectWrite.
- **Risks/edge cases:**
  - Relies on undocumented GDI32 exports; portability/behavior can vary across environments.
  - `create_target_dibsection()` falls back to dummy bitmap and still returns `S_OK`, which can silently degrade rendering.
  - Render path may return `S_OK` even when intermediate alpha texture generation fails in some branches, reducing observability of failures.
  - Font-file loader refcount methods are intentionally nonstandard constants; correctness depends on owning object lifetime discipline.
- **Study notes:**
  - Geometry-sink implementation maps DWrite outlines to GDI path APIs (`MoveToEx/LineTo/PolyBezierTo/CloseFigure`) for outline rendering mode.
  - `create_gdiinterop()` registers an internal custom `IDWriteFontFileLoader` with the factory and unregisters on release.

