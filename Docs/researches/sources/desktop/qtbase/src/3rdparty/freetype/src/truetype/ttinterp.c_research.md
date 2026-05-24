# Research: sources/desktop/qtbase/src/3rdparty/freetype/src/truetype/ttinterp.c

Source group: `group-013950-f41e07204994`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/truetype/ttinterp.c`

- **Purpose:** Implements the TrueType bytecode interpreter runtime (`TT_RunIns`) plus opcode handlers, context lifecycle, projection/move/round math, and CVT/storage mutation logic.
- **Important symbols/config:**
  - `TT_RunIns`, `TT_Run_Context`, `TT_New_Context`, `TT_Load_Context`, `TT_Save_Context`, `TT_Done_Context`.
  - Opcode metadata tables: `Pop_Push_Count`, `opcode_length`, and debug-only `opcode_name`.
  - Rounding and geometry helpers: `Round_*`, `SetSuperRound`, `Project*`, `Dual_Project`, `Compute_Funcs`, `Normalize`.
  - Compile-time switches: `TT_USE_BYTECODE_INTERPRETER`, `TT_SUPPORT_SUBPIXEL_HINTING_MINIMAL`, `TT_CONFIG_OPTION_GX_VAR_SUPPORT`, `FT_DEBUG_LEVEL_TRACE`.
  - Runtime behavior toggles: `pedantic_hinting`, `instruction_trap`, interpreter version checks (`NO_SUBPIXEL_HINTING`, minimal v40 path).
- **Dependencies:** Uses FreeType core math/memory/error/trace macros (`FT_MulFix`, `FT_DivFix`, `FT_THROW`, `FT_TRACE*`, alloc macros), TT types from `ttinterp.h`/`ttobjs.h`, and optionally GX variation state (`ttgxvar.h`).
- **Integration role:** This is the execution engine invoked by size setup (`tt_size_run_fpgm`, `tt_size_run_prep`) and glyph hinting flows; it mutates `TT_ExecContext`, `TT_Size` graphics state, point zones, CVT/storage copies, and returns FreeType error codes used upstream.
- **Risks/edge cases:**
  - Very high complexity and many undocumented compatibility branches (twilight behavior, CVT cut-in nuances, Apple/MS divergences).
  - Different strictness under `pedantic_hinting` can hide malformed-font bugs in non-pedantic mode.
  - Heuristic loop guards (`loopcall_counter_max`, `neg_jump_counter_max`, max opcode count) can still be sensitive to extreme fonts.
  - Architecture-specific fast paths (`TT_MulFix14` asm/intrinsics) increase portability/maintenance risk.
  - Subpixel backward-compatibility hacks can produce mode-dependent behavioral differences.
- **Study notes:** Start from `TT_Run_Context` → `TT_RunIns` dispatch loop, then track how `Compute_Funcs` rewires function pointers and how `GS` fields drive MIRP/MDRP/MIAP behavior; this explains most hinting output differences.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/truetype/ttinterp.h`

- **Purpose:** Declares interpreter contract: execution context layout, rounding constants, code-range/definition records, function-pointer types, and public/local interpreter APIs.
- **Important symbols/config:**
  - Rounding mode constants `TT_Round_*`.
  - `TT_CodeRange_Tag`, `TT_CodeRange`, `TT_DefRecord`, `TT_CallRec`.
  - Core state carrier `TT_ExecContextRec` (stack, zones, CVT/storage, call stack, graphics state, function pointers, loop counters).
  - Optional v40 compatibility fields behind `TT_SUPPORT_SUBPIXEL_HINTING_MINIMAL` (`backward_compatibility`, render `mode`) with extensive design rationale.
  - API surface: `TT_Set_CodeRange`, `TT_Clear_CodeRange`, `TT_New_Context`, `TT_Load_Context`, `TT_Save_Context`, `TT_Run_Context`, `TT_RunIns`.
- **Dependencies:** Includes `ttobjs.h`, thus depends on `TT_Size`, `TT_Face`, `TT_GraphicsState`, glyph zone structs, and FreeType core types/macros.
- **Integration role:** Shared ABI between interpreter implementation (`ttinterp.c`) and object/size management (`ttobjs.c`), ensuring lifecycle and runtime state are consistent.
- **Risks/edge cases:** Large mutable struct with many fields initialized in different phases (`!` vs `@` markers) is error-prone if lifecycle ordering is broken.
- **Study notes:** Use this header as the map of interpreter state ownership; it is the quickest way to understand which fields persist across `fpgm`, `prep`, and glyph execution.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/truetype/ttobjs.c`

- **Purpose:** Implements TrueType object management: face init/done, size init/reset/done, bytecode runtime setup, glyph zone allocation, tricky-font detection, and driver defaults.
- **Important symbols/config:**
  - Glyph zone helpers: `tt_glyphzone_new`, `tt_glyphzone_done`.
  - Tricky-font detection: family-name matching, PDF subset-tag stripping, `cvt/fpgm/prep` checksum matching (`tt_check_trickyness*`).
  - Face lifecycle: `tt_face_init`, `tt_face_done`, table loading (`loca`, `cvt`, `fpgm`, `prep`, `hdmx`), scalable-flag adjustments.
  - Bytecode lifecycle: `tt_size_init_bytecode`, `tt_size_run_fpgm`, `tt_size_run_prep`, `tt_size_done_bytecode`.
  - Size/driver ops: `tt_size_reset`, `tt_size_reset_height`, `tt_driver_init` (interpreter version 35 or 40), `tt_slot_init`.
- **Dependencies:** SFNT service/module interface, glyph loader modules, interpreter (`ttinterp.h`) when enabled, GX variation support (`ttgxvar.h`) when enabled.
- **Integration role:** Bridges font data tables and runtime interpreter context; prepares scaled CVT/state and invokes interpreter programs at the right lifecycle points.
- **Risks/edge cases:**
  - Hardcoded tricky-font heuristics/checksum tables require upkeep and may miss/newly misclassify fonts.
  - Intentional “keep failed `fpgm` state” behavior makes failures persistent by design.
  - Heuristic over-allocation and limits (stack margin, twilight points) balance robustness/perf but are not exact guarantees.
  - Conditional compilation significantly changes behavior across builds.
- **Study notes:** Read `tt_face_init` and `tt_size_init_bytecode` first; they define when hinting infrastructure is created, populated, and executed.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/truetype/ttobjs.h`

- **Purpose:** Declares TrueType driver/face/size object model and bytecode-related shared structs used across loader and interpreter modules.
- **Important symbols/config:**
  - Types: `TT_Driver`, `TT_GlyphSlot`, `TT_DriverRec`, `TT_SizeRec`, `TT_Size_Metrics`.
  - Bytecode-only state: `TT_GraphicsState`, twilight zone in `TT_SizeRec`, context/error flags (`bytecode_ready`, `cvt_ready`).
  - Non-square pixel rationale and metric strategy (`x_ratio`, `y_ratio`, `scale`, `ppem`).
  - Prototypes for face/size/driver/slot functions and bytecode runners.
- **Dependencies:** FreeType internal object and TrueType type headers; conditionally exposes bytecode fields/APIs under `TT_USE_BYTECODE_INTERPRETER`.
- **Integration role:** Central spec tying together `ttobjs.c`, `ttinterp.c`, and other TrueType modules via shared structs and lifecycle function declarations.
- **Risks/edge cases:** Strong cross-module coupling through large structs means field semantics must stay synchronized with implementation and compile-time feature flags.
- **Study notes:** Pair this with `ttinterp.h` to separate “object ownership/lifecycle” from “instruction execution mechanics.”

