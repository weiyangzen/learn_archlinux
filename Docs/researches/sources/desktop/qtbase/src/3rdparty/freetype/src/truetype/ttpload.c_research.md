# Research: sources/desktop/qtbase/src/3rdparty/freetype/src/truetype/ttpload.c

Source group: `group-013951-5515e273ab62`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/truetype/ttpload.c`

### Purpose
Implements TrueType table loading/parsing helpers for a `TT_Face`, especially `loca`, `cvt`, `fpgm`, `prep`, and `hdmx`, plus lookup helpers used later by glyph loading/hinting.

### Important symbols and configuration
- `tt_face_load_loca`, `tt_face_get_location`, `tt_face_done_loca`
- `tt_face_load_cvt`, `tt_face_load_fpgm`, `tt_face_load_prep`
- `tt_face_load_hdmx`, `tt_face_free_hdmx`, `tt_face_get_device_metrics`
- `compare_ppem` (sort comparator for `hdmx` record pointers)
- Build/config gates:
  - `TT_USE_BYTECODE_INTERPRETER`: enables `cvt/fpgm/prep` loading.
  - `TT_CONFIG_OPTION_GX_VAR_SUPPORT`: enables CVT variation application via `tt_face_vary_cvt`.
  - `FT_CONFIG_OPTION_INCREMENTAL`: alters `glyf_offset` handling.
- Uses tracing/error macros (`FT_TRACE*`, `FT_THROW`, `FT_ERR_EQ`) and frame APIs (`FT_FRAME_EXTRACT/ENTER/RELEASE`).

### Dependencies
- Internal FreeType headers: `ftdebug.h`, `ftobjs.h`, `ftstream.h`, `tttags.h`, plus `ttgxvar.h` (conditional), `tterrors.h`.
- `TT_Face` fields heavily used: table directory, header `Index_To_Loc_Format`, glyph count/length, `hdmx_*` storage.
- Requires `face->goto_table(...)` callback for table navigation.

### Integration role
- Core preprocessing step before glyph outline/hint program execution.
- `loca` logic normalizes malformed fonts (mismatched `maxp` vs `loca`, out-of-range offsets) to keep renderer resilient.
- `cvt/fpgm/prep` loaders provide bytecode interpreter inputs.
- `hdmx` loader + binary search helper supply pixel-size-specific advance metrics when present.

### Risks / edge cases handled
- Missing/zero `glyf` tolerated; missing `loca` becomes `Locations_Missing`.
- `loca` table size clamped; mismatch recovery may adjust either `num_locations` or `num_glyphs`.
- Offset bounds checks in `tt_face_get_location` prevent overread; last-entry truncation heuristic for malformed final offset.
- For descending `loca` offsets (`pos2 < pos1`), returns upper-bound size (`glyf_len - pos1`) instead of failing.
- `hdmx` rejects unreasonable/out-of-spec records; repairs known broken `record_size` high bytes (`0xFFFFxxxx` case).
- Potential residual risk: recovery heuristics may silently mask bad font data, yielding degraded metrics rather than hard failure.

### Study notes
- `loca` format switch (`short` entries scaled by 2 vs `long` direct offsets) is central to TT glyph address derivation.
- This file emphasizes “accept but sanitize” strategy for malformed fonts.
- `hdmx` path is increasingly legacy (comment notes variation fonts must not have it), but still supported for compatibility.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/truetype/ttpload.h`

### Purpose
Public internal declaration surface for the TrueType table-loader routines implemented in `ttpload.c`.

### Important symbols/configuration
Declares all loader/cleanup/query entry points:
- `tt_face_load_loca`, `tt_face_get_location`, `tt_face_done_loca`
- `tt_face_load_cvt`, `tt_face_load_fpgm`, `tt_face_load_prep`
- `tt_face_load_hdmx`, `tt_face_free_hdmx`, `tt_face_get_device_metrics`
- Wrapped with `FT_BEGIN_HEADER/FT_END_HEADER`; includes `tttypes.h`; guarded by `TTPLOAD_H_`.

### Dependencies
- Type dependencies from `freetype/internal/tttypes.h` (`TT_Face`, `FT_Face`, `FT_Stream`, scalar types).
- Link-time dependency on implementations in `ttpload.c`.

### Integration role
- Serves as the contract used by other TrueType driver modules to load tables, query glyph locations, and retrieve `hdmx` metrics.
- Keeps table-loading concerns modularized from consumers (glyph loader, interpreter, metrics selection logic).

### Risks / notes
- Header is straightforward; risk is API misuse (e.g., calling query functions before corresponding load functions or after cleanup), which must be controlled by caller lifecycle discipline.
- No inline guards for feature flags here; conditional behavior is implementation-side, so callers should tolerate no-op success in disabled builds (e.g., bytecode tables).

