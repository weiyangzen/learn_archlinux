# Research: sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftdbgmem.c

Source group: `group-013917-e0aefbaede06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftadvanc.c`
- **Purpose:** Implements fast and fallback glyph advance retrieval APIs: `FT_Get_Advance` and `FT_Get_Advances`.
- **Key symbols/config:** `ft_face_scale_advances_`, `ft_load_advances`, `LOAD_ADVANCE_FAST_CHECK`, `FT_ADVANCE_FLAG_FAST_ONLY`, `FT_LOAD_ADVANCE_ONLY`.
- **Dependencies:** Driver hook `face->driver->clazz->get_advances`; fallback path uses `FT_Load_Glyph`; scaling uses `FT_MulFix` and size metrics (`x_scale`/`y_scale`).
- **Integration role:** Central dispatch between driver-optimized advance extraction and generic glyph-load-based extraction.
- **Risks:** Fast path is conditional and may return `Unimplemented_Feature`; missing `face->size` with scaling is an error; relies on exact 26.6->16.16 scaling conventions.
- **Study notes:** Important for text layout performance; variation-font caveat is enforced in driver-specific code, not here.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftbase.c`
- **Purpose:** Single-object build aggregation unit for the FreeType base module.
- **Key symbols/config:** `#define FT_MAKE_OPTION_SINGLE_OBJECT`; direct inclusion of many `.c` files.
- **Dependencies:** Compile-time composition of base sources (`ftobjs.c`, `ftcalc.c`, etc.).
- **Integration role:** Produces a monolithic object for environments preferring/requiring single-compilation-unit builds.
- **Risks:** Include order sensitivity (explicit note: `ftcalc.c` after `FT_MulFix` callers); debugging symbol granularity reduced.
- **Study notes:** No runtime logic; build/layout artifact.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftbase.h`
- **Purpose:** Private base-module declarations and Mac-font helpers.
- **Key symbols/config:** `FT_DECLARE_GLYPH(ft_bitmap_glyph_class|ft_outline_glyph_class|ft_svg_glyph_class)`, `FT_MAC_RFORK_MAX_LEN`, Mac-only open helpers.
- **Dependencies:** `ftobjs.h`; feature gates like `FT_CONFIG_OPTION_MAC_FONTS`.
- **Integration role:** Internal cross-file interface glue for base internals.
- **Risks:** Mac-specific APIs are conditionally exposed and easy to misuse outside guarded builds.
- **Study notes:** Tracks private ABI between `ftglyph.c`, `ftmac.c`, and related base code.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftbbox.c`
- **Purpose:** Exact outline bounding-box computation (`FT_Outline_Get_BBox`), including Bezier extrema.
- **Key symbols/config:** `TBBox_Rec`, `BBox_Conic_Check`, `cubic_peak`, `BBox_Cubic_Check`, `bbox_interface`.
- **Dependencies:** `FT_Outline_Decompose`, fixed-point helpers (`FT_MulDiv`, `FT_MSB`), outline tags.
- **Integration role:** Provides precise bbox beyond control box (`cbox`), used by glyph measurement/render prep.
- **Risks:** Numerical edge behavior in fixed-point iterative peak search; relies on decomposition correctness; potential overflow mitigated by scaling logic.
- **Study notes:** Fast path exits when control/on-point boxes coincide; otherwise decomposes curves.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftbdf.c`
- **Purpose:** Public API bridge for BDF charset/property access.
- **Key symbols/config:** `FT_Get_BDF_Charset_ID`, `FT_Get_BDF_Property`, `FT_Service_BDF`.
- **Dependencies:** Service lookup via `FT_FACE_FIND_SERVICE(..., BDF)`; driver-provided callbacks.
- **Integration role:** Uniform API for format-specific metadata without exposing driver internals.
- **Risks:** Returns `Invalid_Argument` when service/callback absent; output pointers may receive `NULL`.
- **Study notes:** Thin wrappers; behavior is service-driven.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftbitmap.c`
- **Purpose:** Bitmap lifecycle and transforms: init/copy/free, embolden, convert, blend, slot ownership.
- **Key symbols/config:** `FT_Bitmap_Copy`, `ft_bitmap_assure_buffer`, `FT_Bitmap_Embolden`, `FT_Bitmap_Convert`, `FT_Bitmap_Blend`, `FT_GlyphSlot_Own_Bitmap`.
- **Dependencies:** Memory macros (`FT_QALLOC_MULT`, `FT_FREE`), pixel-mode enums, conversion helpers.
- **Integration role:** Shared utility layer for renderers, glyph APIs, and color blending paths.
- **Risks:** Complex pitch-sign and flow handling; some negative-pitch blend branches marked `XXX`; overflow checks around coordinates/pitches are critical.
- **Study notes:** `BGRA` embolden is intentionally no-op; `FT_Bitmap_Blend` computes pre-multiplied output channels.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftcalc.c`
- **Purpose:** Core fixed-point arithmetic and geometry utilities.
- **Key symbols/config:** `FT_MulDiv`, `FT_MulFix`, `FT_DivFix`, `FT_SqrtFixed`, `FT_Vector_NormLen`, matrix/vector transform helpers; dual paths for `FT_INT64` vs non-64-bit.
- **Dependencies:** `ftcalc.h`, `fttrigon.h`, integer/macro portability helpers.
- **Integration role:** Numerical backbone used across hinting, outlines, transforms, and metrics.
- **Risks:** Portability assumptions (signed shifts, two’s complement notes); non-`FT_INT64` fast-path inequalities must avoid overflow.
- **Study notes:** Contains heavily optimized fallback math, not just straightforward reference implementations.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftcid.c`
- **Purpose:** CID-specific metadata API wrappers.
- **Key symbols/config:** `FT_Get_CID_Registry_Ordering_Supplement`, `FT_Get_CID_Is_Internally_CID_Keyed`, `FT_Get_CID_From_Glyph_Index`.
- **Dependencies:** `FT_Service_CID` via `FT_FACE_FIND_SERVICE`.
- **Integration role:** Exposes CID information through stable API while delegating to drivers.
- **Risks:** Defaults to `Invalid_Argument` when unsupported; outputs zero/false on missing data paths.
- **Study notes:** Service dispatch pattern mirrors BDF and other format-specific adapters.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftcolor.c`
- **Purpose:** Color-palette management APIs for COLR/CPAL-style fonts.
- **Key symbols/config:** `FT_Palette_Data_Get`, `FT_Palette_Select`, `FT_Palette_Set_Foreground_Color`; gated by `TT_CONFIG_OPTION_COLOR_LAYERS`.
- **Dependencies:** SFNT/TT face internals (`TT_Face`, `sfnt->set_palette`), `FT_IS_SFNT`.
- **Integration role:** Runtime palette selection and foreground color injection for color glyph rendering.
- **Risks:** Feature-gated stubs return `Unimplemented_Feature`; non-SFNT faces silently no-op with success in enabled build.
- **Study notes:** Caches selected palette index in `ttface->palette_index`.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftdbgmem.c`
- **Purpose:** Optional memory debugger with allocation tracking, leak detection, and fault injection bounds.
- **Key symbols/config:** Enabled by `FT_DEBUG_MEMORY`; `FT_MemTableRec`, `KEEPALIVE`, env vars `FT2_DEBUG_MEMORY`, `FT2_ALLOC_TOTAL_MAX`, `FT2_ALLOC_COUNT_MAX`, `FT2_KEEP_ALIVE`.
- **Dependencies:** Hooks/replaces `FT_Memory` alloc/realloc/free function pointers.
- **Integration role:** Instrumentation layer for diagnosing heap misuse in FreeType and drivers.
- **Risks:** In keep-alive mode memory usage can spike; panic-on-violation exits process; debug-only behavior differs sharply from release.
- **Study notes:** Tracks per call-site stats (`file:line`) and emits sorted dump via `FT_DumpMemory`.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftdebug.c`
- **Purpose:** Debug/error/trace/logging infrastructure.
- **Key symbols/config:** `FT_Message`, `FT_Panic`, `FT_Throw`; trace control `ft_debug_init`, `FT_Trace_*`; logging hooks under `FT_DEBUG_LOGGING`.
- **Dependencies:** `FT2_DEBUG` env parsing; optional `dlg` backend integration.
- **Integration role:** Central runtime diagnostics control plane across FreeType modules.
- **Risks:** Behavior is compile-time-mode dependent; malformed debug strings silently ignored; custom log handlers must be safe.
- **Study notes:** Supports per-component trace levels (`any:3`, etc.) and optional timestamp/component prefixes.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/base/fterrors.c`
- **Purpose:** Maps `FT_Error` codes to human-readable strings.
- **Key symbols/config:** `FT_Error_String`; compile-time inclusion trick with `freetype/fterrors.h` macro redefinition.
- **Dependencies:** Error-string availability gated by `FT_CONFIG_OPTION_ERROR_STRINGS` or `FT_DEBUG_LEVEL_ERROR`.
- **Integration role:** Diagnostics utility for clients/tools.
- **Risks:** Returns `NULL` for out-of-range codes and in builds without string tables.
- **Study notes:** Uses error-category normalization via `FT_ERROR_BASE`.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftfntfmt.c`
- **Purpose:** Returns face font-format identifier strings.
- **Key symbols/config:** `FT_Get_Font_Format`, deprecated alias `FT_Get_X11_Font_Format`.
- **Dependencies:** `FONT_FORMAT` service lookup.
- **Integration role:** Lightweight introspection API for clients deciding format-specific behavior.
- **Risks:** Returns `NULL` if face/service missing.
- **Study notes:** Thin compatibility wrapper only.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftfstype.c`
- **Purpose:** Retrieves embedding/license flags (`fsType`/`FSType`) from fonts.
- **Key symbols/config:** `FT_Get_FSType_Flags`, PostScript extra service, OS/2 table fallback.
- **Dependencies:** `POSTSCRIPT_INFO` service; `FT_Get_Sfnt_Table(FT_SFNT_OS2)`.
- **Integration role:** Exposes embedding restrictions for downstream policy decisions.
- **Risks:** Service fallback ordering matters; returns 0 when unavailable.
- **Study notes:** Explicitly checks PostScript extra first, then SFNT OS/2.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftgasp.c`
- **Purpose:** Exposes TrueType `gasp` table decision bits for a given PPEM.
- **Key symbols/config:** `FT_Get_Gasp`, `FT_GASP_NO_TABLE`.
- **Dependencies:** SFNT face internals (`TT_Face->gasp` ranges).
- **Integration role:** Hinting/rendering policy input from font data.
- **Risks:** Returns no-table sentinel on unsupported/missing data; version 0 masks to legacy bits.
- **Study notes:** Linear scan across gasp ranges until matching `maxPPEM`.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftgloadr.c`
- **Purpose:** Generic glyph-loader object managing base/current outlines and subglyph stacks.
- **Key symbols/config:** `FT_GlyphLoader_New/Reset/Done`, `CheckPoints`, `CheckSubGlyphs`, `Prepare`, `Add`, extra-point support.
- **Dependencies:** FreeType memory macros, outline limits (`FT_OUTLINE_POINTS_MAX`, `...CONTOURS_MAX`).
- **Integration role:** Core helper for composite glyph assembly in drivers.
- **Risks:** Reallocation failures trigger reset; contour index adjustment correctness is critical.
- **Study notes:** Uses growth heuristics and padded capacities to reduce realloc churn.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftglyph.c`
- **Purpose:** High-level glyph object API for bitmap/outline/SVG glyph classes and conversions.
- **Key symbols/config:** class callbacks (`ft_bitmap_glyph_class`, `ft_outline_glyph_class`, `ft_svg_glyph_class`), `FT_Get_Glyph`, `FT_Glyph_Copy`, `FT_Glyph_Transform`, `FT_Glyph_To_Bitmap`, `FT_Done_Glyph`.
- **Dependencies:** Bitmap/outline APIs, renderer dispatch, optional SVG support (`FT_CONFIG_OPTION_SVG`).
- **Integration role:** Client-facing convenience layer decoupling glyph-slot internals from retained glyph objects.
- **Risks:** Ownership and temporary slot semantics in `FT_Glyph_To_Bitmap`; SVG path alloc/free discipline required; advance range checks can fail for huge values.
- **Study notes:** Converts slot advance 26.6 -> 16.16 by `*1024`; bbox modes apply grid-fit/truncate transforms.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftgxval.c`
- **Purpose:** Validation/freeing APIs for GX/AAT and classic kern tables.
- **Key symbols/config:** `FT_TrueTypeGX_Validate`, `FT_TrueTypeGX_Free`, `FT_ClassicKern_Validate`, `FT_ClassicKern_Free`.
- **Dependencies:** Global services `GX_VALIDATE` and `CLASSICKERN_VALIDATE`.
- **Integration role:** Security/robustness surface for pre-validating complex tables.
- **Risks:** Unimplemented service returns feature errors; callers must free returned tables with matching API.
- **Study notes:** Pure service wrappers with strict arg validation.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/base/fthash.c`
- **Purpose:** Internal hash table implementation for string and numeric keys.
- **Key symbols/config:** `ft_hash_*_init/insert/lookup/iterator/free`, mocklisp hash, open-address-like bucket walk with wrap-around.
- **Dependencies:** Internal memory/object helpers.
- **Integration role:** Utility container reused by parsers/components needing lightweight hash maps.
- **Risks:** `hash_bucket` probes backward; correctness depends on insertion/probing invariants; rehash allocation failure propagates.
- **Study notes:** Rehash threshold is about one-third load (`limit = size/3`), favoring lower collision rates.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftinit.c`
- **Purpose:** Library bootstrap/teardown and default module/property setup.
- **Key symbols/config:** `FT_Add_Default_Modules`, `FT_Init_FreeType`, `FT_Done_FreeType`, optional `FT_Set_Default_Properties` parsing `FREETYPE_PROPERTIES`.
- **Dependencies:** module list from `FT_CONFIG_MODULES_H`; system memory backend `FT_New_Memory`.
- **Integration role:** Primary entrypoint path for creating configured FreeType library instances.
- **Risks:** Module-add failures are logged but non-fatal; env property parser is strict and silently stops on malformed tokens.
- **Study notes:** Logging init/deinit hooks around library lifecycle when enabled.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftlcdfil.c`
- **Purpose:** LCD subpixel filtering/geometry APIs plus bbox padding helper.
- **Key symbols/config:** `ft_lcd_padding`, `FT_Library_SetLcdFilterWeights`, `FT_Library_SetLcdFilter`, `FT_Library_SetLcdGeometry`; dual compile paths by `FT_CONFIG_OPTION_SUBPIXEL_RENDERING`.
- **Dependencies:** library fields `lcd_weights`/`lcd_geometry`, render modes `LCD` and `LCD_V`.
- **Integration role:** Affects subpixel rendering quality and required bitmap extents.
- **Risks:** Feature availability differs by build; some APIs become stubs (`Unimplemented_Feature`).
- **Study notes:** In subpixel-enabled path, 5-tap filter weights are configurable; geometry API is not implemented there.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftmac.c`
- **Purpose:** macOS-specific resource-fork/suitcase/FOND/LWFN font loading and `FT_New_Face` overrides.
- **Key symbols/config:** `FT_New_Face_From_*` family, `parse_fond`, `read_lwfn`, `FT_FSPathMakeRes`, `PREFER_LWFN`, heavy `FT_MACINTOSH` gating.
- **Dependencies:** Carbon/CoreServices APIs, resource manager calls, Type1/SFNT open helpers from `ftbase.h`.
- **Integration role:** Platform adapter enabling legacy Mac font containers beyond plain file-stream fonts.
- **Risks:** Large surface of deprecated APIs and platform version conditionals; numerous path/resource edge cases; resource size overflow checks are essential.
- **Study notes:** If resource-fork probing fails, code falls back to normal `FT_Open_Face` on data-fork paths.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftmm.c`
- **Purpose:** Multiple Master / OpenType variation API surface, including design/blend coordinates, weight vectors, named instances.
- **Key symbols/config:** `FT_Get_MM_Var`, `FT_Set_Var_Design_Coordinates`, `FT_Set_MM_Blend_Coordinates`, `FT_Set_Named_Instance`; service helpers `ft_face_get_mm_service`/`_mvar_service`.
- **Dependencies:** services `MULTI_MASTERS` and `METRICS_VARIATIONS`; face flags (`FT_FACE_FLAG_VARIATION`); autohint finalizer.
- **Integration role:** Central state mutation point for variation instance selection and metric recomputation.
- **Risks:** Internal service return conventions include sentinel negatives (`-1`, `-2`); incorrect caller assumptions can desync variation state; autohint cache invalidation is mandatory and handled here.
- **Study notes:** Also updates PostScript naming via `construct_ps_name` when available.

