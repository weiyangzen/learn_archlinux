# Research: sources/gaming/wine/dlls/wineps.drv/printproc.c

Source group: `group-019755-68ac5c963fba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/wineps.drv/graphics.c`
- **Purpose:** Implements core vector/raster GDI drawing ops (line/rect/arc/ellipse/poly/path/pixel/region) by converting them to PostScript writer calls.
- **Important symbols/config:**
  - `PSDRV_XWStoDS()` width transform helper (`LPtoDP` based).
  - `PSDRV_DrawLine()` decides `stroke` vs `newpath` depending on `pen.style` and `pathdepth`.
  - `PSDRV_DrawArc()` shared implementation for Arc/Chord/Pie (`lines` = 0/1/2).
  - `paint_path()` converts current GDI path (`GetPath`) into PostScript path commands.
  - Passthrough special case in `PSDRV_Rectangle()` for `passthrough_active + R2_NOP`.
- **Dependencies:** `psdrv.h` state (`print_ctx`), Win32 GDI APIs (`LPtoDP`, `GetPath`, `GetPolyFillMode`), spool writers (`PSDRV_Write*`, `write_spool`).
- **Integration role:** Geometry backend used by print processor replay (`printproc.c`) and direct driver drawing calls.
- **Risks/edge cases:**
  - Heavy reliance on coordinate conversion correctness and arc angle math.
  - Dynamic allocations for poly/path operations; failure handling mostly returns `FALSE`.
  - `poly_bezier()` loop copies from `pts` each iteration without visible pointer advance; worth verifying intended behavior.
- **Study notes:** Trace call chain from `hmf_proc()` records (e.g., `EMR_POLYGON`, `EMR_ARC`) into these routines to understand rendered PS output.

### FILE: `sources/gaming/wine/dlls/wineps.drv/init.c`
- **Purpose:** Driver init/teardown, default devmode handling, printer capability loading, AFM→NTF import path, `print_ctx` creation/reset.
- **Important symbols/config:**
  - `DefaultDevmode` static baseline (`DM_*` flags, Letter, 300dpi, simplex, etc.).
  - `DllMain()` sets `c_locale`, initializes Unix bridge, loads font metrics, imports NTF data.
  - `convert_afm_to_ntf()` builds in-memory NTF structures (`glyph_set`, `font_mtx`, `IFIMETRICS`) from AFM list.
  - `PSDRV_FindPrinterInfo()` parses PPD, builds driver-extra devmode tables (slots/resolutions/pages/font subs/fonts), caches in `printer_list`.
  - `PSDRV_open_printer_dc()` bridges to `unix_open_dc`.
- **Dependencies:** Registry (`Software\\Wine\\Fonts\\NTFFile`), Winspool APIs (`OpenPrinterW`, `GetPrinterW`, `SetPrinterW`), PPD parser, AFM list, Unix call stubs (`WINE_UNIX_CALL`).
- **Integration role:** Central bootstrapping/config authority for everything else (`printproc`, geometry/text/PS emission).
- **Risks/edge cases:**
  - Complex realloc-based buffer building in `convert_afm_to_ntf()`.
  - Devmode size/offset sanity is critical; malformed spooler devmodes can break assumptions.
  - Global cache/list lifetime and heap ownership must stay consistent.
- **Study notes:** Start with `PSDRV_FindPrinterInfo()` to understand how printer PPD + registry data become runtime `Devmode`.

### FILE: `sources/gaming/wine/dlls/wineps.drv/ntf.h`
- **Purpose:** Defines binary layout structs for NTF import/export data used by font metric pipeline.
- **Important symbols/config:** `ntf_header`, `list_entry`, `glyph_set`, `code_page`, `font_mtx`, `width_range`, `GLYPH_SET_OMIT_CP`.
- **Dependencies:** Consumed by `init.c` AFM→NTF serialization and Unix-side NTF import call.
- **Integration role:** Contract between Windows-side metric extraction and Unix-side printer/font info import.
- **Risks/edge cases:** Struct field assumptions (`int` sizes, offsets) require ABI consistency across producer/consumer.
- **Study notes:** Map each `*_off`/`size` field to `convert_afm_to_ntf()` writes for validation.

### FILE: `sources/gaming/wine/dlls/wineps.drv/pen.c`
- **Purpose:** Pen selection/state translation from GDI pen objects to PostScript stroke parameters.
- **Important symbols/config:**
  - Dash presets: `PEN_dash`, `PEN_dot`, `PEN_dashdot`, etc.
  - `PSDRV_SelectPen()` handles `LOGPEN`/`EXTLOGPEN`, width transforms, join/endcap/style mapping, dash setup.
  - `PSDRV_SetPen()` emits color/line state lazily (`ctx->pen.set` guard).
- **Dependencies:** GDI object APIs (`GetObjectW`, `GetDCPenColor`), shared color conversion (`PSDRV_CreateColor`), PS writer (`PSDRV_WriteSetPen`).
- **Integration role:** Used before stroking in geometry/text underline code paths.
- **Risks/edge cases:**
  - Extended pen user styles only partly supported (`FIXME` comment).
  - Non-user dashed wide pens are forced to solid (intentional compatibility behavior).
- **Study notes:** Compare style mapping to PostScript `setlinewidth/setlinejoin/setlinecap/setdash` in `ps.c`.

### FILE: `sources/gaming/wine/dlls/wineps.drv/ppd.c`
- **Purpose:** Parses PPD files into internal `PPD` model (pages, bins, duplex, resolutions, constraints, fonts, defaults).
- **Important symbols/config:**
  - `PageTrans[]` maps PPD page names to Windows `DMPAPER_*`.
  - Tuple parser pipeline: `PSDRV_PPDGetNextTuple()` + value decoders (`quoted`, `invocation`, hex decode).
  - `parse_resolution()` includes tolerance for malformed vendor entries.
  - Override hooks via printer registry key `"PPD Overrides"` for defaults.
- **Dependencies:** File mapping APIs, locale-aware numeric parsing (`_sscanf_l` + `c_locale`), Winspool printer data APIs.
- **Integration role:** Feeds `PRINTERINFO`/devmode build in `init.c`; directly controls feature invocation strings sent in `ps.c`.
- **Risks/edge cases:**
  - Fixed line buffer (`257`) and strict tuple formatting can skip malformed long lines.
  - Extensive heap allocations with partial cleanup paths.
  - Unknown tokens often degrade to warnings/FIXMEs instead of hard failure.
- **Study notes:** For capability bugs, inspect parsed `*PageSize/*InputSlot/*Duplex` and resulting invocation strings first.

### FILE: `sources/gaming/wine/dlls/wineps.drv/printproc.c`
- **Purpose:** Implements print processor for EMF spool input (`NT EMF 1.003`) and replays records into PostScript driver ops.
- **Important symbols/config:**
  - `struct pp_data` processor state, including `print_ctx`, brush patterns, path mode, text justification state stack.
  - EMF spool handling: `PrintDocumentOnPrintProcessor()` reads `EMRI_*` records; `print_metafile()` replays `EMR_*`.
  - Core dispatcher: `hmf_proc()` maps many EMR opcodes to `PSDRV_*` functions.
  - Image pipeline: `stretch_blt`, `mask_blt`, `plg_blt`, `set_di_bits_to_device`, `gradient_fill`.
  - Text pipeline: `ext_text_out()` + internal bidi/shaping (`BIDI_Reorder`, Uniscribe `Script*` calls).
- **Dependencies:** Winspool/print processor APIs, GDI/EMF APIs, Uniscribe (`usp10`), NT GDI internals (`NtGdi*`), driver rendering APIs.
- **Integration role:** Main runtime bridge from spooler data to driver drawing and final PS emission.
- **Risks/edge cases:**
  - Very large surface area of EMR handling; unsupported records are skipped with `FIXME`.
  - Complex coordinate/clipping math in stretch/mask/plg blits can drift on rounding/flip cases.
  - Many temp DC/bitmap allocations; leaks or object misuse are high-risk areas during error paths.
- **Study notes:** End-to-end trace: `PrintDocumentOnPrintProcessor` → `print_metafile` → `hmf_proc` → `PSDRV_*` (graphics/text/ps writers).

### FILE: `sources/gaming/wine/dlls/wineps.drv/ps.c`
- **Purpose:** Low-level PostScript/DSC emission helpers (document/page headers, graphics primitives, color, font setup, image/pattern data).
- **Important symbols/config:**
  - DSC templates (`psadobe`, `psheader`, `psnewpage`, `psfooter`) and prolog.
  - CUPS job ticket comments (`media`, `sides`, `copies`, `collate`, input slot marker).
  - Passthrough wrappers: `passthrough_enter()/leave()` + automatic leave in `PSDRV_WriteSpool()`.
  - Feature emission via `PSDRV_WriteFeature()` and `PSDRV_WritePageSize()`.
- **Dependencies:** `print_ctx` job/devmode/PPD state, spool sink (`write_spool`), locale-aware float formatting (`c_locale`).
- **Integration role:** Final serialization layer used by all higher-level modules.
- **Risks/edge cases:**
  - Many `sprintf`-style builds; careful buffer sizing is required.
  - PostScript correctness depends on call ordering (clip/save/restore/page state).
  - Title escaping and binary-like data encoding paths must remain robust.
- **Study notes:** Validate output sequence around document/page lifecycle: `WriteHeader` → `WriteNewPage` → drawing ops → `WriteEndPage` → `WriteFooter`.

### FILE: `sources/gaming/wine/dlls/wineps.drv/psdlg.h`
- **Purpose:** Dialog/control/string resource IDs for PostScript driver UI.
- **Important symbols/config:** `IDD_*` control IDs, `IDS_DPI`.
- **Dependencies:** Used by UI resource/dialog code (not shown in this chunk).
- **Integration role:** Static interface constants for printer property dialogs.
- **Risks/edge cases:** Low risk; mainly ID collision/regression risk if resources drift.
- **Study notes:** Cross-check with `.rc` resource definitions when editing dialog behavior.

### FILE: `sources/gaming/wine/dlls/wineps.drv/psdrv.h`
- **Purpose:** Central public/internal header for wineps driver: core structs, enums, and function prototypes.
- **Important symbols/config:**
  - Runtime state models: `print_ctx`, `JOB`, `PSFONT/PSPEN/PSBRUSH`, `PRINTERINFO`, `PPD`.
  - Rendering data carriers: `ps_bitblt_coords`, `ps_image_bits`, `ps_brush_pattern`.
  - Font metadata structs (`AFM`, `FONTFAMILY`, download types).
  - Passthrough state enum and key utility `strdupW`.
- **Dependencies:** Includes Win32/GDI/spool headers, Unix bridge header, Wine list utilities.
- **Integration role:** Shared contract tying together parser, init, print processor, graphics/text/font/image, and spool layers.
- **Risks/edge cases:** Any struct layout or semantic change here has broad cross-module impact.
- **Study notes:** Use this file as the map of module boundaries and expected call interfaces.

### FILE: `sources/gaming/wine/dlls/wineps.drv/text.c`
- **Purpose:** Text rendering path for PostScript driver (`ExtTextOut` handling, including vertical Japanese run splitting).
- **Important symbols/config:**
  - `build_vertical_runs()` detects tategaki behavior for `@`-prefixed vertical fonts.
  - `PSDRV_ExtTextOut()` handles `ETO_OPAQUE`, `ETO_CLIPPED`, run-based font mode switching.
  - `PSDRV_Text()` emits glyphs (download vs builtin fonts), supports per-char advances (`ETO_PDY`/`lpDx`).
- **Dependencies:** Font selection/setters, glyph index lookup (`GetGlyphIndicesW`), writer functions (`WriteMoveTo`, glyph show paths).
- **Integration role:** Called from print processor text replay and any direct text draw operations.
- **Risks/edge cases:**
  - Vertical run logic depends on orientation table and font naming convention (`@font`).
  - `lpDx` handling and segmented runs can desync if indices/counts mismatch.
- **Study notes:** Pair with `printproc.c::ext_text_out()` for full text shaping/reordering + final glyph emission flow.

### FILE: `sources/gaming/wine/dlls/wineps.drv/type1.c`
- **Purpose:** On-demand Type1 font download generation from TrueType glyph outlines.
- **Important symbols/config:**
  - `TYPE1` tracks emitted glyph bitmap (`glyph_sent`) and `emsize`.
  - `T1_download_header()` writes Type1 font dictionary scaffold into PS stream.
  - Glyph extraction/parsing helpers: `get_hmetrics`, `get_glyf_pos`, `append_simple_glyph`, `append_complex_glyph`.
  - Charstring encoder (`STR`, `str_add_num/cmd/point`) emits Type1 commands (`hsbw`, `rmoveto`, `rlineto`, `rrcurveto`, `endchar`).
- **Dependencies:** TrueType table reads via `GetFontData` (`head/loca/glyf/hmtx`), PS spool writers.
- **Integration role:** Used when font strategy chooses downloadable fonts rather than builtin metrics-only rendering.
- **Risks/edge cases:**
  - Complex glyph composition/transforms are non-trivial; hinting/instruction handling is intentionally simplified.
  - No CFF support (`FIXME`); relies on glyf/loca tables.
  - Realloc-heavy paths for glyph buffers and sent-tracking arrays.
- **Study notes:** For font output issues, compare generated charstrings against glyph contour parsing (especially composite glyph transforms).

