# Research: sources/gaming/wine/dlls/wineps.drv/corefonts.c

Source group: `group-019752-323ec2169670`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/wineps.drv/Makefile.in`
- **Purpose**: Build manifest for Wine’s PostScript printer driver module (`wineps.drv`) and companion Unix lib (`wineps.so`).
- **Important symbols/config**:
  - `MODULE = wineps.drv`, `UNIXLIB = wineps.so`
  - `IMPORTS = user32 gdi32 advapi32 win32u`, `DELAYIMPORTS = winspool`
  - `UNIX_LIBS = -lwin32u -lm`
  - `SOURCES` lists rendering/font/print pipeline units.
- **Dependencies**: Win32 GDI/user APIs + spooler (`winspool`) + Unix-side helper/libm.
- **Integration role**: Defines full compilation unit boundary; ties together text, bitmap, clipping, font metrics, and print-proc code paths.
- **Risks**: Build/link failures if imports or delay-load assumptions drift; broad source list means high coupling.
- **Study notes**: Use this file as the feature map for tracing runtime behavior across source units.

---

### `sources/gaming/wine/dlls/wineps.drv/afm.c`
- **Purpose**: Shared AFM metric management for Type1/TrueType integration in PS driver.
- **Important symbols/config**:
  - Global list: `FONTFAMILY *PSDRV_AFMFontList`
  - List lifecycle: `PSDRV_FreeAFMList`, `PSDRV_AddAFMtoList`, `PSDRV_FindAFMinList`
  - Metric lookup: `PSDRV_UVMetrics` (binary-search by `UV`)
  - Width calc: `PSDRV_CalcAvgCharWidth` with weighted lowercase+space fallback to `MeanCharWidth`
  - Loader path: `PSDRV_GetFontMetrics` => `PSDRV_GetType1Metrics()` then `AddBuiltinAFMs()`
- **Dependencies**: `psdrv.h` types (`AFM`, `AFMMETRICS`, `FONTFAMILY`), `PSDRV_Heap`, builtins from `corefonts.c`.
- **Integration role**: Central font-metrics registry consumed by text/font selection and width/layout logic.
- **Risks**:
  - Duplicate font names are non-fatal (warn+ignore), so override behavior depends on insertion order.
  - Symbol-font UV hack (`0xF000` private-use remap) is compatibility logic that can hide encoding bugs.
- **Study notes**: Ordering matters: user Type1 metrics are loaded before builtins, enabling user override.

---

### `sources/gaming/wine/dlls/wineps.drv/bitblt.c`
- **Purpose**: Implements `PatBlt` for PS backend (solid/pattern fill and basic black/white raster ops).
- **Important symbols/config**:
  - Entry: `PSDRV_PatBlt(print_ctx*, ps_bitblt_coords*, DWORD rop)`
  - Supported ROPs: `PATCOPY`, `BLACKNESS`, `WHITENESS`; others `FIXME` + `FALSE`.
- **Dependencies**: Clip helpers (`PSDRV_SetClip/ResetClip`), brush pipeline (`PSDRV_Brush`), PS emitters (`WriteRectangle`, `WriteFill`, `WriteSetColor`), color conversion (`PSDRV_CreateColor`).
- **Integration role**: Bridges GDI pattern/ROP semantics into PS path/fill operations.
- **Risks**: Limited ROP coverage can cause rendering mismatches for unsupported operations.
- **Study notes**: All paths are wrapped with clip + `gsave/grestore`, preserving graphics state isolation.

---

### `sources/gaming/wine/dlls/wineps.drv/bitmap.c`
- **Purpose**: Bitmap/image output path (`PutImage`) from DIB input to PostScript image/imagemask data stream.
- **Important symbols/config**:
  - Format gate in `PSDRV_PutImage`: only `biPlanes==1`, `BI_RGB`, bpp `{1,4,8,24}`
  - Encoders: `RLE_encode` then `ASCII85_encode`
  - 1bpp optimization: `PSDRV_WriteImageMaskHeader` uses `imagemask`
  - Color mode: grayscale conversion for 24bpp when printer `ColorDevice == CD_False`
- **Dependencies**: DIB structs, heap alloc, clip helpers, PS stream writers (`WriteImage`, `WriteData`, etc.), grayscale weights from `color.c`.
- **Integration role**: Core raster path for BitBlt/StretchDIB-like print rendering.
- **Risks**:
  - Non-byte-aligned source bit offsets are not handled (`FIXME`).
  - Potentially large transient allocations for RLE/ASCII85 buffers.
  - Only subset of DIB formats supported; caller may receive `ERROR_BAD_FORMAT`.
- **Study notes**: BGR→RGB channel swap and top-down/bottom-up handling are explicit and worth tracing for orientation bugs.

---

### `sources/gaming/wine/dlls/wineps.drv/brush.c`
- **Purpose**: Select/apply brush state and execute fill/hatch/pattern operations.
- **Important symbols/config**:
  - Selection/state: `PSDRV_SelectBrush`, `PSDRV_SetDCBrushColor`
  - Execution: `PSDRV_Brush(ctx, EO)` with `EO` selecting fill rule
  - Styles handled: `BS_SOLID`, `BS_HATCHED`, `BS_NULL`, `BS_PATTERN`, `BS_DIBPATTERN`
  - Pattern brush requires `LanguageLevel > 1`
- **Dependencies**: GDI brush APIs (`GetObjectA`, stock/DC brush), color creation, clip/fill emitters, pattern dict writer.
- **Integration role**: Shared fill backend for rectangles, paths, and brush-dependent drawing calls.
- **Risks**:
  - Returns `FALSE` while inside path construction (`ctx->pathdepth`), so caller sequencing matters.
  - Hatch rendering relies on rotate+clip strokes; small transform bugs can produce visual artifacts.
  - Level-1 PS printers cannot do pattern brushes.
- **Study notes**: `ctx->brush.set` invalidation is key cache-control for color/pattern emission.

---

### `sources/gaming/wine/dlls/wineps.drv/builtin.c`
- **Purpose**: Builtin-font activation and glyph-name-based text emission.
- **Important symbols/config**:
  - `PSDRV_WriteSetBuiltinFont`: gets `font_info` via `ExtEscape(PSDRV_GET_BUILTIN_FONT_INFO)` then calls `PSDRV_WriteSetFont`
  - `PSDRV_WriteBuiltinGlyphShow`: maps chars via `ExtEscape(PSDRV_CHECK_WCHAR)` + AGL lookup (`find_ag_name`) then `PSDRV_WriteGlyphShow`
- **Dependencies**: Driver-specific escape codes, Adobe glyph list tables (`PSDRV_AGLbyUV`), PS font writer APIs.
- **Integration role**: Enables text output through builtin PS fonts when selected by driver logic.
- **Risks**: Missing AGL entries log errors and skip glyphs (text loss for unmapped codepoints).
- **Study notes**: `PSDRV_CHECK_WCHAR` indicates encoding normalization happens outside this file.

---

### `sources/gaming/wine/dlls/wineps.drv/clipping.c`
- **Purpose**: Converts GDI clipping regions into PostScript clipping operations.
- **Important symbols/config**:
  - `PSDRV_AddClip`: region serialization; optimized single-rect path vs array path (`clippath`)
  - `PSDRV_SetClip` / `PSDRV_ResetClip`: per-operation clip bracketing using `GetRandomRgn(...,3)` and `gsave/grestore`
- **Dependencies**: Region APIs (`GetRegionData`, `CreateRectRgn`), PS clip emitters.
- **Integration role**: Ensures each drawing operation uses current GDI clip while preserving ability to emit raw PS outside operation clips.
- **Risks**:
  - Heap alloc failure silently drops added clipping in `PSDRV_AddClip`.
  - Complex region array emission may be expensive for highly fragmented clips.
- **Study notes**: Design explicitly avoids persistent narrowing of clip path by resetting via graphics-state stack.

---

### `sources/gaming/wine/dlls/wineps.drv/color.c`
- **Purpose**: COLORREF to PostScript color conversion and text/background color state updates.
- **Important symbols/config**:
  - `rgb_to_grayscale_scale()` fixed weights `{0.3, 0.59, 0.11}`
  - `PSDRV_CreateColor` chooses `PSCOLOR_RGB` vs `PSCOLOR_GRAY` based on `ppd->ColorDevice`
  - Setters: `PSDRV_SetBkColor`, `PSDRV_SetTextColor`
- **Dependencies**: `print_ctx`, PPD color capability, PS color structs.
- **Integration role**: Shared color translation for brush, text, and bitmap grayscale paths.
- **Risks**: Grayscale coefficients are hard-coded (`FIXME configurable`), so device/profile mismatch is possible.
- **Study notes**: Checks unexpected high-byte COLORREF type and logs `FIXME`, useful when debugging palette/special color refs.

---

### `sources/gaming/wine/dlls/wineps.drv/corefonts.c`
- **Purpose**: Generated static database of Adobe core font AFM metrics and metadata used as builtin fallback/coverage.
- **Important symbols/config**:
  - Massive `AFMMETRICS` arrays per face/style
  - `AFM` objects define names, family, encoding scheme, style info, Win metrics, bounding boxes
  - Export list: `const AFM * const PSDRV_BuiltinAFMs[]` terminated by `NULL`
  - File header: generated artifact, “DO NOT EDIT”
- **Dependencies**: `psdrv.h` AFM structures; consumed by `afm.c` (`AddBuiltinAFMs`).
- **Integration role**: Provides deterministic builtin font metrics when external AFM/TTF data is missing or overridden.
- **Risks**:
  - Large static footprint and potential maintenance drift if regeneration process changes.
  - `FontSpecific` encodings (e.g., Symbol, ZapfDingbats) rely on special mapping behavior elsewhere.
- **Study notes**: Focus on `PSDRV_BuiltinAFMs` ordering and `EncodingScheme` differences; raw metric tables are data, not logic.

