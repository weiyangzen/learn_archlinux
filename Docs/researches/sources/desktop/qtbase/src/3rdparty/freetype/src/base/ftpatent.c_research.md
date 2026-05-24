# Research: sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftpatent.c

Source group: `group-013918-c023dcf24034`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftobjs.c`

- **Purpose**
  - Core FreeType object/runtime implementation: stream opening, face/size/glyph-slot lifecycle, glyph loading/render dispatch, charmap selection, module/renderer registration, library init/shutdown, and many public API entry points.
- **Important symbols/config**
  - Object lifecycle: `FT_Open_Face`, `FT_New_Face`, `FT_Done_Face`, `FT_New_Size`, `FT_Done_Size`, `FT_New_GlyphSlot`, `FT_Done_GlyphSlot`.
  - Glyph pipeline: `FT_Load_Glyph`, `FT_Render_Glyph_Internal`, `ft_glyphslot_preset_bitmap`, `ft_glyphslot_grid_fit_metrics`.
  - Module/service plumbing: `FT_Add_Module`, `FT_Remove_Module`, `ft_module_get_service`, `ft_service_list_lookup`.
  - Compile-time branches: `FT_CONFIG_OPTION_MAC_FONTS`, `FT_CONFIG_OPTION_SVG`, `FT_CONFIG_OPTION_INCREMENTAL`, `GRID_FIT_METRICS`, `FT_DEBUG_LEVEL_TRACE`.
- **Dependencies**
  - Heavy dependency hub: internal stream (`ftstream`), validators, SFNT/PS services, cmap/kern/tt-engine services, renderer classes, Mac resource-fork helpers, SVG interface.
- **Integration role**
  - Central orchestrator between public API and font drivers/renderers/services.
  - Owns driver face lists and renderer list ordering; sets defaults (Unicode charmap, transform identity, initial size/slot).
- **Risks**
  - Complex error-path ownership (external vs internal streams, partial object init).
  - Transform/autohint/load-flag interactions are subtle and regression-prone.
  - Mac fallback loading paths add format-detection complexity.
  - Library/module shutdown ordering is critical (explicit hacky reverse removal noted).
- **Study notes**
  - Read in call-flow order: `FT_Open_Face` → `open_face` → `FT_Load_Glyph` → `FT_Render_Glyph_Internal`.
  - Track ownership flags (`FT_GLYPH_OWN_BITMAP`, `FT_FACE_FLAG_EXTERNAL_STREAM`) and refcounts.

---

## `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftotval.c`

- **Purpose**
  - Thin API wrapper for OpenType layout table validation and cleanup.
- **Important symbols/config**
  - `FT_OpenType_Validate`, `FT_OpenType_Free`.
  - Uses service `OPENTYPE_VALIDATE` via `svotval`.
- **Dependencies**
  - Depends on face-global service lookup in `ftobjs` and module-provided validator service.
- **Integration role**
  - Exposes public validation entrypoint; delegates all real parsing/validation to service implementation.
- **Risks**
  - Caller must pass all output table pointers; strict argument requirements.
  - Returned table buffers must be released with `FT_OpenType_Free`.
- **Study notes**
  - Treat as dispatch layer; validation logic lives in service modules, not here.

---

## `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftoutln.c`

- **Purpose**
  - Outline geometry utilities: decomposition, allocation/free, validation, transforms, emboldening, orientation, and direct outline raster render entrypoints.
- **Important symbols/config**
  - Decomposition: `FT_Outline_Decompose` (handles on/conic/cubic traversal and implicit points).
  - Memory/lifecycle: `FT_Outline_New`, `FT_Outline_Done`, `FT_Outline_Copy`, `FT_Outline_Check`.
  - Geometry: `FT_Outline_Get_CBox`, `FT_Outline_Translate`, `FT_Outline_Reverse`, `FT_Outline_Transform`, `FT_Outline_Get_Orientation`, `FT_Outline_EmboldenXY`.
  - Rendering bridge: `FT_Outline_Render`, `FT_Outline_Get_Bitmap`.
- **Dependencies**
  - Uses core math helpers (`FT_MulFix`, vector norm, overflow-safe macros), renderer list from library.
- **Integration role**
  - Shared geometry backend used by loaders, renderers, and client API consumers.
- **Risks**
  - Invalid contour/tag topology can fail decomposition.
  - Embolden/orientation behavior depends on winding correctness.
  - Large-coordinate checks prevent overflow but can reject malformed/extreme outlines.
- **Study notes**
  - Decompose loop is key for understanding how TrueType/CFF outlines are converted to callbacks.
  - Orientation + reverse-fill flag interplay matters for raster correctness.

---

## `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftpatent.c`

- **Purpose**
  - Backward-compatibility stubs for obsolete TrueType patent APIs.
- **Important symbols/config**
  - `FT_Face_CheckTrueTypePatents`, `FT_Face_SetUnpatentedHinting` always return `FALSE`.
- **Dependencies**
  - None functionally; includes are legacy-compatible.
- **Integration role**
  - Preserves ABI/API for older callers without enabling any behavior.
- **Risks**
  - Potential caller confusion if expecting meaningful patent-state behavior.
- **Study notes**
  - Safe to treat as deprecated no-op compatibility surface.

---

## `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftpfr.c`

- **Purpose**
  - Public API helpers for PFR-specific metrics/kerning/advance access.
- **Important symbols/config**
  - `FT_Get_PFR_Metrics`, `FT_Get_PFR_Kerning`, `FT_Get_PFR_Advance`.
  - Service probe helper `ft_pfr_check` (`PFR_METRICS` service).
- **Dependencies**
  - Delegates to driver service when available; falls back to generic metrics/kerning behavior when not.
- **Integration role**
  - Format-specific adapter from common `FT_Face` to PFR service.
- **Risks**
  - Fallback paths may return `Unknown_File_Format`/`Invalid_Argument`; caller must handle non-PFR faces.
- **Study notes**
  - Service-based pattern mirrors other format-specific wrappers in base/.

---

## `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftpsprop.c`

- **Purpose**
  - Property set/get handlers for PostScript-family drivers (`cff`, `type1`, `t1cid`), including parsing environment-property strings.
- **Important symbols/config**
  - Set: `ps_property_set`; Get: `ps_property_get`.
  - Properties: `"darkening-parameters"`, `"hinting-engine"`, `"no-stem-darkening"`, `"random-seed"` (set side).
  - Conditional parsing via `FT_CONFIG_OPTION_ENVIRONMENT_PROPERTIES`; old engine gates via `CFF_CONFIG_OPTION_OLD_ENGINE`, `T1_CONFIG_OPTION_OLD_ENGINE`.
- **Dependencies**
  - Operates on `PS_Driver` state; consumed through generic property APIs in `ftobjs.c`.
- **Integration role**
  - Implements module-level policy knobs for raster quality/hinting behavior.
- **Risks**
  - Misconfigured parameters can degrade rendering or trigger errors.
  - Property availability differs by compile flags/module.
- **Study notes**
  - Validate property contracts against `ftdriver.h`; string-parsed env path is stricter than it looks (comma format, bounds checks).

---

## `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftrfork.c`

- **Purpose**
  - Mac resource-fork parsing and path-guessing support for embedded/sidecar resource data.
- **Important symbols/config**
  - Header/map parsing: `FT_Raccess_Get_HeaderInfo`, `FT_Raccess_Get_DataOffsets`.
  - Guess orchestration: `FT_Raccess_Guess`.
  - Rule-based guessers (`apple_double`, `darwin_*`, `vfat`, `linux_*`) under `FT_CONFIG_OPTION_GUESSING_EMBEDDED_RFORK`.
  - Darwin VFS rule classifier: `ft_raccess_rule_by_darwin_vfs`.
- **Dependencies**
  - Uses stream I/O primitives and resource constants/types from `ftrfork.h`; called by Mac font fallback logic in `ftobjs.c`.
- **Integration role**
  - Enables non-standard font container discovery on non-Mac and mixed filesystems.
- **Risks**
  - High parser fragility surface: offset arithmetic, signed/unsigned bounds, malformed fork maps.
  - Platform/path heuristics can produce false candidates and extra I/O.
- **Study notes**
  - Focus on integer-boundary checks in header/data-offset readers; they are core safety barriers.

---

## `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftsnames.c`

- **Purpose**
  - API access to SFNT `name` table records and language-tag records (not glyph names).
- **Important symbols/config**
  - `FT_Get_Sfnt_Name_Count`, `FT_Get_Sfnt_Name`, `FT_Get_Sfnt_LangTag`.
  - Feature gate: `TT_CONFIG_OPTION_SFNT_NAMES` (otherwise unimplemented stubs).
- **Dependencies**
  - Uses `TT_Face` name-table structures and stream for lazy loading record strings.
- **Integration role**
  - Provides metadata retrieval path used by clients for naming/localization info.
- **Risks**
  - Lazy loading mutates cached entry pointers; stream read failure zeroes length.
  - Requires SFNT face and valid index/langID range.
- **Study notes**
  - `langID > 0x8000` handling maps to OpenType lang-tag extension records.

---

## `sources/desktop/qtbase/src/3rdparty/freetype/src/base/ftstream.c`

- **Purpose**
  - Low-level stream abstraction: seek/read/frames/endian helpers/structured field parsing used across all table loaders.
- **Important symbols/config**
  - Core ops: `FT_Stream_Seek`, `FT_Stream_ReadAt`, `FT_Stream_TryRead`, `FT_Stream_EnterFrame`, `FT_Stream_ExitFrame`.
  - Primitive readers: `FT_Stream_ReadUShort`, `...ReadULongLE`, etc.
  - Structured decode: `FT_Stream_ReadFields`.
  - Memory-stream setup: `FT_Stream_OpenMemory`; closure: `FT_Stream_Close`.
- **Dependencies**
  - Uses allocator hooks and debug/error tracing; called ubiquitously by parsers and services.
- **Integration role**
  - Foundational I/O safety layer for all binary table access.
- **Risks**
  - Frame API misuse (nested frames, missing exit) can leak/corrupt parser state.
  - Position/size checks are central to preventing out-of-bounds reads.
- **Study notes**
  - Understand difference between callback-backed streams (`read` function) and memory-backed streams.
  - `FT_Stream_ReadFields` drives many compact table loaders; field descriptors are effectively parser bytecode.

