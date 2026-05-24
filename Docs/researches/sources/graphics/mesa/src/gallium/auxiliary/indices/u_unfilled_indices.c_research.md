# Research: sources/graphics/mesa/src/gallium/auxiliary/indices/u_unfilled_indices.c

Source group: `group-020987-5cb993e31134`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/auxiliary/indices/u_indices.c`
- **Purpose:** Runtime selector for index translation/generation behavior for primitive conversion, provoking-vertex convention alignment, primitive-restart handling, and index-size normalization.
- **Important symbols/config:**
  - `u_index_prim_type_convert(...)`: maps unsupported input primitive to a supported output primitive (often to lines/triangles/quads fallback).
  - `u_index_translator(...)`: for indexed draws; chooses output primitive, output index size, output count, and concrete `u_translate_func`.
  - `u_index_generator(...)`: for non-indexed draws; chooses `u_generate_func`.
  - `u_index_count_converted_indices(...)`: cardinality math for each primitive transform.
  - `translate_byte_to_ushort(...)`: explicit 8-bit to 16-bit index expansion path.
- **Dependencies:** Uses function-pointer tables (`translate`, `generate`, `translate_quads`, `generate_quads`) and helpers from generated/private layer (`u_indices_priv.h`, `u_index_init()`).
- **Integration role:** Core dispatch layer consumed by higher-level conversion frontends (notably `u_primconvert.c`) and unfilled mode utilities.
- **Risks:** Count formulas assume valid `nr` for each primitive topology; under-sized `nr` (e.g., strip/fan) can underflow unsigned arithmetic if not pre-trimmed by caller.
- **Study notes:** Fast-path returns `U_TRANSLATE_MEMCPY` when primitive and PV already match; otherwise dispatches into precomputed conversion table.

## `sources/graphics/mesa/src/gallium/auxiliary/indices/u_indices.h`
- **Purpose:** Public API contract for index translation/generation and unfilled-polygon conversion helpers.
- **Important symbols/config:**
  - Constants: `PV_FIRST/PV_LAST`, `PR_DISABLE/PR_ENABLE`.
  - Typedefs: `u_translate_func`, `u_generate_func`.
  - Modes: `enum indices_mode` (`U_TRANSLATE_*`, `U_GENERATE_*`).
  - APIs: `u_index_translator`, `u_index_generator`, `u_unfilled_translator`, `u_unfilled_generator`.
  - Inline: `u_index_size_convert()` normalizes to 16-bit or 32-bit output.
- **Dependencies:** Pulls `util/compiler.h` and Gallium primitive definitions via `pipe/p_defines.h`.
- **Integration role:** Shared interface between generated conversion backends and Gallium callers.
- **Risks:** API expects caller to provide correct `nr`, `start`, and buffer sizing; misuse can corrupt memory in downstream function pointers.
- **Study notes:** Header comments clearly separate indexed (`DrawElements`) vs non-indexed (`DrawArrays`) conversion flows.

## `sources/graphics/mesa/src/gallium/auxiliary/indices/u_indices_gen.py`
- **Purpose:** Code generator that emits the large matrix of primitive translation/generation functions plus table initialization.
- **Important symbols/config:**
  - Domain enums: `INTYPES`, `OUTTYPES`, `PVS`, `PRS`, `PRIMS`.
  - Emitters: `emit_funcs()`, `emit_all_inits()`, `emit_init()`.
  - Geometry writers: `do_line`, `do_tri`, `do_quad`, adjacency variants, and primitive-specific loops.
  - `prim_restart(...)` template logic inserts restart-aware checks/fills.
- **Dependencies:** Python stdlib (`argparse`, `itertools`, `typing`); generated C includes `u_indices_priv.h`, debug/memory helpers.
- **Integration role:** Produces the dispatchable implementation tables consumed by `u_indices.c` via `u_index_init()`.
- **Risks:** Generator correctness is critical; subtle template mistakes replicate across all primitive/type/PV combinations.
- **Study notes:** Script emits both triangle-output and quad-output paths (`OUT_TRIS`, `OUT_QUADS`) to preserve hardware quad support when available.

## `sources/graphics/mesa/src/gallium/auxiliary/indices/u_indices_priv.h`
- **Purpose:** Internal helpers/constants for index type mapping and memcpy-based translation shortcuts.
- **Important symbols/config:**
  - Type indices: `IN_UINT8/16/32`, `OUT_UINT16/32`, `PRIM_COUNT`.
  - Helpers: `in_size_idx(...)`, `out_size_idx(...)`.
  - Fast translators: `translate_memcpy_uint`, `translate_memcpy_ushort`.
- **Dependencies:** `u_indices.h`, compiler utils, C `memcpy`/`assert` availability via included headers.
- **Integration role:** Shared private substrate used by hand-written C and generated C.
- **Risks:** `translate_memcpy_*` use `int*`/`short*` casts; relies on expected type widths and alignment assumptions.
- **Study notes:** `PRIM_COUNT` derived from enum max value, coupling to `mesa_prim` ordering.

## `sources/graphics/mesa/src/gallium/auxiliary/indices/u_primconvert.c`
- **Purpose:** Frontend utility that applies index/primitive conversion during draw submission, including buffer mapping/upload and state adaptation.
- **Important symbols/config:**
  - Context/config: `primconvert_context`, `primconvert_config` (`primtypes_mask`, `restart_primtypes_mask`, `fixed_prim_restart`).
  - Entry points: `util_primconvert_draw_vbo`, `util_primconvert_draw_vertex_state`.
  - Core pipeline: `primconvert_init_draw(...)` handles trim, optional prim-restart rewrite, translator selection, output allocation, data rewrite.
- **Dependencies:** Gallium draw/state/util modules (`u_draw`, `u_prim_restart`, `u_upload_mgr`, etc.) and `u_indices` APIs.
- **Integration role:** Driver-facing wrapper used in `pipe->draw_vbo()`/vertex-state paths to emulate unsupported primitives.
- **Risks:**
  - Multiple rewrite stages (restart rewrite + primitive rewrite) increase complexity and bug surface.
  - Requires careful min/max index invalidation; code does this explicitly, but downstream driver assumptions remain sensitive.
  - Potential allocation pressure for large converted draws (`rewrite_buffer`, uploader allocations).
- **Study notes:** Handles indirect draws by CPU readback (`util_draw_indirect_read`) then replays as direct converted draws.

## `sources/graphics/mesa/src/gallium/auxiliary/indices/u_primconvert.h`
- **Purpose:** Public header for primconvert lifecycle, config, rasterizer PV capture, and draw wrapper entry points.
- **Important symbols/config:**
  - `struct primconvert_config` with primitive support masks and fixed restart behavior.
  - API surface: create/destroy, save PV state, draw wrappers for VBO and vertex-state paths.
- **Dependencies:** `pipe/p_state.h`.
- **Integration role:** Driver includes this to opt into conversion/emulation layer.
- **Risks:** Caller must keep saved PV (`flatshade_first`) synchronized with current rasterizer state for correct provoking-vertex behavior.
- **Study notes:** Provides both simple constructor (`primtypes_mask`) and full config constructor.

## `sources/graphics/mesa/src/gallium/auxiliary/indices/u_unfilled_gen.py`
- **Purpose:** Generator for conversion functions used to emulate unfilled polygon modes (line/point) from triangle-family primitives.
- **Important symbols/config:**
  - Primitive set focused on triangle-like inputs: `PRIMS` excludes point/line base modes.
  - Emitters: `emit_funcs`, `emit_init`, with tables `generate_line` and `translate_line`.
  - Geometry emitters convert faces to edge lists (`do_tri`, `do_quad`).
- **Dependencies:** Python stdlib; generated C includes `u_indices[_priv].h` and Gallium headers.
- **Integration role:** Produces code used by `u_unfilled_indices.c` include-based composition.
- **Risks:** Known overdraw tradeoff is documented (shared edges emitted repeatedly); performance impact possible.
- **Study notes:** No primitive-restart dimension here; scope is strictly unfilled-mode expansion.

## `sources/graphics/mesa/src/gallium/auxiliary/indices/u_unfilled_indices.c`
- **Purpose:** Runtime selector/helpers for unfilled polygon emulation (points or line edges) for indexed and non-indexed draws.
- **Important symbols/config:**
  - Local helpers: `translate_ubyte_ushort`, `generate_linear_ushort`, `generate_linear_uint`, `nr_lines(...)`.
  - APIs: `u_unfilled_translator(...)`, `u_unfilled_generator(...)`.
  - Uses generated tables: `translate_line`, `generate_line`.
- **Dependencies:** `u_indices.h`, `u_indices_priv.h`, `util/u_prim.h`; generated companion C is included into build unit.
- **Integration role:** Specialized branch used when OpenGL polygon mode needs line/point emulation and hardware lacks direct support.
- **Risks:**
  - `u_unfilled_translator` point-mode switch appears to select mismatched memcpy helpers for 16-bit vs 32-bit (`case 2` uses `translate_memcpy_uint`, `case 4` uses `translate_memcpy_ushort`), which looks suspicious and worth verification.
  - `nr_lines` relies on reduced primitive assumptions and caller-side validity checks.
- **Study notes:** Enforces `u_reduced_prim(prim) == MESA_PRIM_TRIANGLES`; this module is intentionally limited to triangle-derived primitives.

