# Research: sources/graphics/mesa/src/compiler/nir/nir_unlower_io_to_vars.c

Source group: `group-020877-09036a8af4e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/compiler/nir/nir_unlower_io_to_vars.c`
- **Purpose:** Reconstructs NIR I/O variables from lowered I/O intrinsics, and optionally rewrites intrinsics to deref-based loads/stores (`nir_unlower_io_to_vars`).
- **Important symbols/config:** `io_desc`, `parse_intrinsic`, `gather_component_masks`, `create_vars`, `unlower_io_to_vars`; `keep_intrinsics` mode; interpolation markers (`VAR_INDEX_INTERP_AT_PIXEL`, `VAR_INTERP_UNDEF`).
- **Dependencies:** `nir_builder`, intrinsic IO semantics (`nir_io_semantics`), GLSL type helpers (`glsl_*`), stage-specific shader info (`nir->info.*`).
- **Integration role:** Bridge for drivers/passes that require variable+deref I/O form after intrinsic-based lowering; also normalizes variable ordering/counts and VS dual-slot input handling.
- **Risks/edge cases:** Heavy stage-specific branching (VS/FS/TCS/TES/GS/MESH), compact I/O special handling, indirect array merging, barycentric mode interactions, explicit assertions for unsupported/flexible interpolation modes, TODO for indirect dvec4 inputs.
- **Study notes:** Read flow in pass order: component mask collection -> var creation/merging -> intrinsic rewrite; many correctness constraints are encoded as asserts in `parse_intrinsic` and overlap-merging logic.

## `sources/graphics/mesa/src/compiler/nir/nir_use_dominance.c`
- **Purpose:** Computes dominance/post-dominance on the **SSA use graph** (instruction -> its uses), not CFG dominance.
- **Important symbols/config:** `nir_use_dom_node`, `nir_use_dominance_state`, `intersect`, `calc_dominance`, `nir_calc_use_dominance_impl`; query APIs for immediate dominator, LCA, and dominance test.
- **Dependencies:** NIR instruction indexing (`instr->index`), use iteration APIs, reorderability check for intrinsics.
- **Integration role:** Analysis utility for motion/planning of computations across shader boundaries or preamble decisions based on use-graph post-dominators.
- **Risks/edge cases:** Only post-dominance implemented (`dominance` path is `UNREACHABLE` TODO); clobbers `nir_instr::index`; dummy root semantics matter for side-effecting/no-use instructions.
- **Study notes:** The algorithm is Cooper-Harvey-Kennedy adapted to reverse order for post-dominance; understand why `if` uses and no-dest intrinsics map to dummy root.

## `sources/graphics/mesa/src/compiler/nir/nir_validate.c`
- **Purpose:** Debug-only (`#ifndef NDEBUG`) structural/semantic validator for NIR IR, SSA correctness, control flow, and metadata consistency.
- **Important symbols/config:** `validate_state`, `validate_assert`, source-tagging (`SRC_TAG_SEEN`) for use-list uniqueness, per-instruction validators (`validate_*_instr`), metadata validators (`validate_dominance`, `validate_live_defs`, `validate_divergence`, `validate_loop_info`), entrypoints `nir_validate_shader` / `nir_validate_ssa_dominance`.
- **Dependencies:** Core NIR APIs, metadata recomputation APIs, util hash/set/bitset/sparse-bitset, threading mutex for failure dumps, `nir_xfb_info`.
- **Integration role:** Compiler safety net used to catch pass bugs early; emits annotated shader dump and aborts on failure.
- **Risks/edge cases:** Expensive and assert-heavy; temporarily mutates metadata/tag bits then restores; relies on strict invariants for structured/unstructured CFG, IO semantics, deref chains, intrinsic formats/alignment.
- **Study notes:** Best entry path is `validate_function_impl`: variable validation -> block/CF walk -> source-tag reconciliation -> metadata + SSA dominance cross-check.

## `sources/graphics/mesa/src/compiler/nir/nir_vla.h`
- **Purpose:** Convenience macros for stack VLAs using `alloca`.
- **Important symbols/config:** `NIR_VLA`, `NIR_VLA_FILL`, `NIR_VLA_ZERO`; backed by `c99_alloca.h`.
- **Dependencies:** `alloca`, `memset`.
- **Integration role:** Lightweight temporary array allocation in NIR code without heap overhead.
- **Risks/edge cases:** `_length` is evaluated twice in fill/zero macros; side-effect expressions are unsafe; large lengths risk stack pressure.
- **Study notes:** Prefer precomputed length locals when using `NIR_VLA_FILL`/`ZERO`.

## `sources/graphics/mesa/src/compiler/nir/nir_worklist.c`
- **Purpose:** Small helpers for populating NIR worklists.
- **Important symbols/config:** `nir_block_worklist_add_all`, `nir_instr_worklist_add_ssa_srcs`, callback `nir_instr_worklist_add_srcs_cb`.
- **Dependencies:** `nir_worklist.h`, `nir.h`, source iteration (`nir_foreach_src`).
- **Integration role:** Utility glue used by optimization passes to seed worklists from blocks or instruction SSA dependencies.
- **Risks/edge cases:** `nir_instr_worklist_add_ssa_srcs` blindly enqueues all SSA-defining source instructions; dedup behavior depends on worklist type.
- **Study notes:** Pair this with header semantics: block worklist is unique, instruction worklist is intentionally non-unique.

## `sources/graphics/mesa/src/compiler/nir/nir_worklist.h`
- **Purpose:** Declares two worklist flavors for NIR passes.
- **Important symbols/config:** Block worklist macros wrapping `u_worklist` (unique, keyed by `block->index`); `nir_instr_worklist` (vector-backed, non-unique), plus push/pop/iterate helpers.
- **Dependencies:** `util/u_worklist.h`, `util/u_vector.h`, `util/set.h`, `nir_defines.h`.
- **Integration role:** Common scheduling primitive for iterative optimization/analysis passes.
- **Risks/edge cases:** Instruction worklist may contain duplicates by design; caller must guard with pass flags or idempotent processing; must respect init/fini lifecycle.
- **Study notes:** Read comments around DCE rationale: non-unique queue was measured cheaper than set-based uniqueness in target use-case.

## `sources/graphics/mesa/src/compiler/nir/nir_xfb_info.h`
- **Purpose:** Defines transform feedback (XFB) metadata structures and gather/print API.
- **Important symbols/config:** `NIR_MAX_XFB_BUFFERS/STREAMS`, `nir_xfb_buffer_info`, `nir_xfb_output_info`, `nir_xfb_info`, `nir_xfb_varyings_info`, `nir_xfb_info_size`.
- **Dependencies:** `nir_defines.h`, GLSL type references (`const struct glsl_type *`), std headers.
- **Integration role:** Shared schema for passes/drivers that compute or consume XFB output layout (buffer/stream/offset/component mapping).
- **Risks/edge cases:** Flexible-array structs require exact allocation sizing; 16-bit/high-16/mediump upconvert flags are easy to mishandle in store lowering/backends.
- **Study notes:** Track relationship between `outputs[]` packing and `buffers_written/streams_written`; verify callers allocate via `nir_xfb_info_size(output_count)`.

