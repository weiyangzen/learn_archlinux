# Research: sources/desktop/qtbase/src/3rdparty/freetype/src/pshinter/pshnterr.h

Source group: `group-013938-29dc117b3e46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/pshinter/module.mk`
- **Purpose:** Registers the PSHinter module in FreeType’s module table generation flow.
- **Important symbols/configuration:** `FTMODULE_H_COMMANDS += PSHINTER_MODULE`; `PSHINTER_MODULE` emits `pshinter_module_class` and descriptor string `"Postscript hinter module"`.
- **Dependencies:** Relies on build macros like `OPEN_DRIVER`, `CLOSE_DRIVER`, `ECHO_DRIVER*`.
- **Integration role:** Connects compiled module class to runtime module discovery.
- **Risks:** If omitted or macro wiring changes, module compiles but won’t be exposed to the engine.
- **Study notes:** This file is metadata glue, not algorithm logic.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/pshinter/pshalgo.c`
- **Purpose:** Core PostScript hint fitting algorithm; transforms outline points using recorded hints + global blue/width metrics.
- **Important symbols/configuration:** `ps_hints_apply` (top-level entry), `psh_hint_table_*` lifecycle/activation, `psh_hint_align`, `psh_glyph_*` point classification/interpolation stages, thresholds `PSH_STRONG_THRESHOLD`/`_MAXIMUM`.
- **Dependencies:** `pshalgo.h` data model; `pshglob.h` globals and blue snapping; `pshnterr.h`; FreeType internals (`ftcalc`, `ftobjs`, debug macros).
- **Integration role:** Runs after hint recording (`pshrec`) and global metric setup (`pshglob`), then writes fitted coordinates back into `FT_Outline`.
- **Risks:** Complex stateful pipeline (mask activation, parent-child hint relationships, per-dimension passes); many heuristic thresholds can affect rendering regressions; recursive parent fitting in `psh_hint_align` could be fragile if hint graph assumptions break.
- **Study notes:** Main flow per dimension is: load points -> extrema detection -> align stems -> find strong/blue points -> interpolate strong -> interpolate normal -> contour interpolation -> save points. `hint_mode` toggles snapping and stem adjustment behavior.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/pshinter/pshalgo.h`
- **Purpose:** Internal spec/types for the fitting algorithm.
- **Important symbols/configuration:** `PSH_HintRec`, `PSH_Hint_TableRec`, `PSH_PointRec`, `PSH_ContourRec`, `PSH_GlyphRec`; flag macros for hint state (`ACTIVE`, `FITTED`) and point state (`STRONG`, `EXTREMUM`, `EDGE_MIN/MAX`, etc.); `ps_hints_apply` declaration.
- **Dependencies:** Includes `pshrec.h` (recorded hint source) and `pshglob.h` (global metrics/blues).
- **Integration role:** Shared contract between algorithm body and recorder/global modules.
- **Risks:** Heavy macro-based flag manipulation can hide invariants; debug-only fields alter struct layout under `DEBUG_HINTER`.
- **Study notes:** Distinguishes immutable glyph analysis flags (`flags`) from per-dimension fitting flags (`flags2`).

## `sources/desktop/qtbase/src/3rdparty/freetype/src/pshinter/pshglob.c`
- **Purpose:** Manages global hint metrics derived from font private dict (standard widths/heights, blue zones) and scales them for device transforms.
- **Important symbols/configuration:** `psh_globals_new/destroy/set_scale`; blue zone processing `psh_blues_set_zones*`, `psh_blues_scale_zones`, `psh_blues_snap_stem`; width scaling `psh_globals_scale_widths`.
- **Dependencies:** `T1_Private` input data; FreeType fixed-point helpers (`FT_MulFix`, `FT_DivFix`, `FT_PIX_ROUND`).
- **Integration role:** Supplies per-size/per-transform globals consumed by `pshalgo`.
- **Risks:** Blue zone sanitization/merging is heuristic and order-sensitive; scale-dependent overshoot suppression (`blue_scale`, `blue_shift`, `blue_threshold`) can cause subtle visual changes.
- **Study notes:** `psh_globals_set_scale` recalculates Y-dimension blue zones when Y scale/delta changes; family blues can override normal zones if close enough.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/pshinter/pshglob.h`
- **Purpose:** Defines global hinting data structures and APIs.
- **Important symbols/configuration:** limits `PS_GLOBALS_MAX_BLUE_ZONES`, `PS_GLOBALS_MAX_STD_WIDTHS`; `PSH_DimensionRec`, `PSH_BluesRec`, `PSH_AlignmentRec`; `PSH_BLUE_ALIGN_*` flags; declarations for `psh_globals_set_scale` and `psh_blues_snap_stem`.
- **Dependencies:** FreeType public/internal PS hints headers.
- **Integration role:** Interface boundary between module-level global setup and per-glyph fitting.
- **Risks:** Fixed-size arrays cap zone/width counts; overflow/truncation behavior depends on upstream population discipline.
- **Study notes:** Dimension mapping is explicit: `[0]` is X/vertical hints, `[1]` is Y/horizontal hints.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/pshinter/pshinter.c`
- **Purpose:** Single-object build aggregator for PSHinter.
- **Important symbols/configuration:** `FT_MAKE_OPTION_SINGLE_OBJECT`; includes `pshalgo.c`, `pshglob.c`, `pshmod.c`, `pshrec.c`.
- **Dependencies:** Build system must select this in single-object mode (`rules.mk`).
- **Integration role:** Produces one compilation unit to simplify/static-link single builds.
- **Risks:** Include-order coupling; macro leakage across included C files if not carefully isolated.
- **Study notes:** No logic of its own; packaging-only source.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/pshinter/pshmod.c`
- **Purpose:** FreeType module wrapper exposing PSHinter services to drivers.
- **Important symbols/configuration:** `PS_Hinter_ModuleRec`; lifecycle `ps_hinter_init`/`ps_hinter_done`; accessors `pshinter_get_globals_funcs`, `_get_t1_funcs`, `_get_t2_funcs`; `FT_DEFINE_MODULE(pshinter_module_class)`.
- **Dependencies:** `pshrec` for hint recorder, `pshglob` for globals funcs, FreeType module API macros.
- **Integration role:** Bridges core logic to Type1/CFF driver interfaces via function tables.
- **Risks:** Interface pointer setup must remain consistent (`t1_funcs.hints`, `t2_funcs.hints` both bound to shared `ps_hints` state).
- **Study notes:** Module version range is `0x10000L` to `0x20000L`; `get_interface` callback is `NULL` because interface is pre-bound.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/pshinter/pshmod.h`
- **Purpose:** Declares module class symbol for external registration/use.
- **Important symbols/configuration:** `FT_DECLARE_MODULE( pshinter_module_class )`.
- **Dependencies:** `ftmodapi.h`.
- **Integration role:** Header-level hook for module registration and cross-unit references.
- **Risks:** Minimal; mismatch with class name in `pshmod.c` would break linking.
- **Study notes:** Pure declaration header.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/pshinter/pshnterr.h`
- **Purpose:** Defines PSHinter-scoped FreeType error namespace.
- **Important symbols/configuration:** `FT_ERR_PREFIX PSH_Err_`; `FT_ERR_BASE FT_Mod_Err_PShinter`; includes `fterrors.h`.
- **Dependencies:** FreeType error macro machinery (`ftmoderr.h`, `fterrors.h`).
- **Integration role:** Ensures module returns correctly namespaced error codes.
- **Risks:** Macro-order sensitive include pattern; incorrect prefix/base would misclassify errors.
- **Study notes:** Specification-only, no runtime code.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/pshinter/pshrec.c`
- **Purpose:** Records Type1/Type2 hint operators into normalized hint/mask/counter structures consumed by fitter.
- **Important symbols/configuration:** hint table alloc/grow (`ps_hint_table_*`), mask operations (`ps_mask_*`, `ps_mask_table_*`), dimension/session controls (`ps_dimension_*`, `ps_hints_open/close`), T1/T2 adapters (`t1_hints_*`, `t2_hints_*`).
- **Dependencies:** FreeType memory/error/debug helpers; `pshrec.h` structs; `pshalgo.h` for apply call.
- **Integration role:** Front-end ingestion layer from font programs to `ps_hints_apply`.
- **Risks:** Bitmask indexing and split between X/Y hints in Type2 (`bit_count` checks, source offsets) is easy to break; counter-mask merging logic is order-sensitive and uses unsigned wraparound loops.
- **Study notes:** Handles Type1 ghost stems and `hstem3/vstem3` counters; Type2 uses delta-encoded stem coords and explicit `hintmask/cntrmask` bitsets.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/pshinter/pshrec.h`
- **Purpose:** Internal recorder API and data model for hint capture.
- **Important symbols/configuration:** `PS_HintRec`, `PS_MaskRec`, `PS_DimensionRec`, `PS_HintsRec`; enum `PS_HINT_TYPE_1/2`; recorder init/done and T1/T2 function table init declarations.
- **Dependencies:** `pshints.h` driver interfaces, `pshglob.h` for apply-time globals.
- **Integration role:** Shared schema between parser-facing APIs and recorder implementation.
- **Risks:** `PS_HintsRec.magic` exists but not enforced in shown code; macro `ps_hint_is_active` references `PS_HINT_FLAG_ACTIVE` (not defined in this header), indicating potential legacy/dead macro risk.
- **Study notes:** Cleanly separates recorded raw hints from fitted hint structures in `pshalgo.h`.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/pshinter/rules.mk`
- **Purpose:** Build rules for compiling/linking PSHinter in both multi-object and single-object modes.
- **Important symbols/configuration:** `PSHINTER_DIR`, `PSHINTER_COMPILE`, source/header lists, object targets `PSHINTER_DRV_OBJ_M` and `PSHINTER_DRV_OBJ_S`, updates `DRV_OBJS_S/M`.
- **Dependencies:** Global build vars (`SRC_DIR`, `OBJ_DIR`, `CC`, `ANSIFLAGS`, `FT_CFLAGS`, `FREETYPE_H`, etc.).
- **Integration role:** Ensures PSHinter sources are compiled with correct include paths and included in driver object lists.
- **Risks:** Divergence between source lists and `pshinter.c` include aggregator can cause mode-specific build failures.
- **Study notes:** Single build compiles only `pshinter.c` but depends on all component sources/headers for rebuild triggers.

