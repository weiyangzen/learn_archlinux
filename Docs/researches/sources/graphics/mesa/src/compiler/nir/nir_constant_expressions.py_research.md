# Research: sources/graphics/mesa/src/compiler/nir/nir_constant_expressions.py

Source group: `group-020858-93649a2be7c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/compiler/nir/nir_constant_expressions.py`
- **Purpose:** Python+Mako generator for C constant-folding evaluators (`evaluate_<op>()`, `nir_eval_const_opcode()`), driven by `nir_opcodes`.
- **Important symbols/config:** `op_bit_sizes()` (bit-width dispatch), `get_const_field()` (maps NIR type to `nir_const_value` field), `evaluate_op()` template body (per-component vs vector ops, float rounding/FTZ/denorm handling, poison mask propagation).
- **Dependencies:** `nir_opcodes` metadata; generated C relies on many Mesa util headers (`half_float`, `softfloat`, `format_utils`, etc.) and NIR execution-mode helpers (`nir_is_rounding_mode_*`, `nir_is_denorm_flush_to_zero`).
- **Integration role:** Central codegen bridge between opcode metadata and runtime constant evaluation semantics in NIR optimization/lowering.
- **Risks:** Template complexity makes subtle correctness bugs easy; notable suspicious index typo in generated FTZ path (`_dst_val[i]` vs `_dst_val[_i]`) for unsized float outputs.
- **Study notes:** Read with generated C output side-by-side; track special cases (1-bit ints, bool canonicalization to `0/-1`, float16 RTZ/RTNE).

### `sources/graphics/mesa/src/compiler/nir/nir_control_flow.c`
- **Purpose:** Mutates NIR control-flow trees while preserving CFG/phi/jump invariants.
- **Important symbols/config:** Block/link helpers (`link_blocks`, `unlink_blocks`, `replace_pred_succs`), split/stitch machinery (`split_block_*`, `stitch_blocks`), extraction/reinsertion APIs (`nir_cf_extract`, `nir_cf_reinsert`, `nir_cf_delete`), jump fixup (`nir_handle_add_jump`, `nir_handle_remove_jump`), unstructured sorting (`nir_sort_unstructured_blocks`).
- **Dependencies:** `nir_control_flow_private.h`, NIR block/phi/jump APIs, metadata invalidation via `nir_progress`.
- **Integration role:** Core infrastructure used by many NIR passes for safe CF insertion, movement, deletion, and CFG maintenance.
- **Risks:** Easy to break dominance/SSA/phi consistency; extracted CF lists are intentionally “not fully consistent” until reinsert/delete; moving loop control flow across loop boundaries is invalid.
- **Study notes:** Start from invariants in file header, then trace `split_block_cursor()` and `stitch_blocks()` as the fundamental transformation primitives.

### `sources/graphics/mesa/src/compiler/nir/nir_control_flow.h`
- **Purpose:** Public API for control-flow insertion, extraction/motion, reinsertion, and deletion.
- **Important symbols/config:** `nir_cf_node_insert*`, `nir_cf_extract/reinsert/delete`, `nir_cf_list` container, `nir_remove_after_cf_node`, loop continue-construct toggles.
- **Dependencies:** `nir.h`; implemented mostly in `nir_control_flow.c`.
- **Integration role:** Stable front door for passes that need structural CF edits without reimplementing CFG repairs.
- **Risks:** API explicitly does not guarantee SSA dominance after motion; callers must repair SSA as needed.
- **Study notes:** The long comment block is essential: it defines phi ownership rules and illegal transformations.

### `sources/graphics/mesa/src/compiler/nir/nir_control_flow_private.h`
- **Purpose:** Internal header exposing jump-maintenance helpers for instruction-level insertion/removal code paths.
- **Important symbols/config:** `nir_handle_add_jump`, `nir_handle_remove_jump`.
- **Dependencies:** Includes public `nir_control_flow.h`.
- **Integration role:** Internal contract separating general CF APIs from lower-level jump CFG repair hooks.
- **Risks:** Misuse outside intended insertion/removal flows can desync successors/preds.
- **Study notes:** Treat as private; check callsites before changing signatures/semantics.

### `sources/graphics/mesa/src/compiler/nir/nir_conversion_builder.h`
- **Purpose:** Inline builder helpers for typed conversion with explicit rounding/clamping semantics.
- **Important symbols/config:** `nir_convert_with_rounding()` orchestration; rounding helpers (`nir_round_float_to_int/float/int_to_float`); range logic (`nir_alu_type_range_contains_type_range`, `nir_get_clamp_limits`, `nir_clamp_to_type_range`); rounding simplifier.
- **Dependencies:** `nir_builder.h`, `nir_builtin_builder.h`, math constants/macros (`INFINITY`, `FLT_MAX`, `DBL_MAX`, `FP16_MAX_F`).
- **Integration role:** Shared utility for lowering/spec-compliant numeric conversion behavior across frontends/backends.
- **Risks:** Several `UNREACHABLE` paths assume upstream simplification; wrong assumptions around fp16 overflow/rounding or signed edge-cases can silently miscompile.
- **Study notes:** Follow `nir_convert_with_rounding()` end-to-end; it encodes most policy decisions (trivial vs nontrivial path, fast-math disabling, pre/post clamp timing).

### `sources/graphics/mesa/src/compiler/nir/nir_defines.h`
- **Purpose:** Lightweight core NIR declarations/types for users that don’t need full `nir.h`.
- **Important symbols/config:** Forward declarations; `nir_variable_mode` bitfield taxonomy; `nir_alu_type` encoding (base type OR size); `nir_address_format`; `nir_const_value` union; helpers for component validity and type decomposition.
- **Dependencies:** util macros/enum operators.
- **Integration role:** Foundational ABI-ish definitions reused broadly across compiler components.
- **Risks:** Bit encoding is contract-critical; changing enum values/masks can break serialization, lowering, and type conversion logic.
- **Study notes:** Understand `NIR_ALU_TYPE_SIZE_MASK` / `BASE_TYPE_MASK`; many other files depend on this exact representation.

### `sources/graphics/mesa/src/compiler/nir/nir_deref.c`
- **Purpose:** Deref-path utilities, alias comparison, cleanup/fixup passes, and deref optimization/transformation pass logic.
- **Important symbols/config:** Path API (`nir_deref_path_init/finish`), dead deref cleanup, complexity checks, offset/stride computation, mode/type fixups, alias comparison (`nir_compare_derefs*`), rematerialization, major optimizer `nir_opt_deref_impl`, PLS/helper updates, image intrinsic format update.
- **Dependencies:** `nir_deref.h`, `nir.h`, `nir_builder.h`, GLSL type helpers, hash/set infra.
- **Integration role:** Key pass infrastructure for pointer-like IR normalization and simplification, enabling later optimization/codegen.
- **Risks:** Cast/alignment/mode propagation must preserve aliasing and memory semantics; many optimizations intentionally conservative around casts/ptr_as_array to avoid unsound transformations.
- **Study notes:** Focus on `opt_deref_cast`, `opt_deref_ptr_as_array`, and `compare_deref_paths` for highest semantic density.

### `sources/graphics/mesa/src/compiler/nir/nir_deref.h`
- **Purpose:** Public declarations for deref path handling, offset building, and deref alias comparison.
- **Important symbols/config:** `nir_deref_path`, `nir_deref_and_path`, `nir_deref_compare_result` flags and APIs.
- **Dependencies:** `nir.h`.
- **Integration role:** Header contract for deref-aware optimization and analysis passes.
- **Risks:** Compare-result is bitfield semantics (not enum-exclusive); callers must test flags correctly.
- **Study notes:** Read alongside `compare_deref_paths` implementation to interpret containment/equality/alias bits correctly.

### `sources/graphics/mesa/src/compiler/nir/nir_divergence_analysis.c`
- **Purpose:** Implements SSA/control-flow divergence analysis (including loop-specific behavior and many intrinsic-specific rules).
- **Important symbols/config:** `divergence_state`; instruction visitors (`visit_alu/intrinsic/tex/deref/jump`); phi-class handling (`visit_if_merge_phi`, `visit_loop_header_phi`, `visit_loop_exit_phi`); loop invariance logic; entrypoints `nir_divergence_analysis_impl`, `nir_custom_divergence_analysis`, `nir_has_divergent_loop`.
- **Dependencies:** `nir.h`, intrinsic metadata/tables, shader-stage/options flags.
- **Integration role:** Supplies divergence metadata used by lowering/scheduling/backends for correctness and performance decisions.
- **Risks:** Huge intrinsic switch is fragile to new opcodes; missing cases default to divergent in release (safe but pessimizing) and assert in debug.
- **Study notes:** Start with state flags (`divergent_cf`, loop break/continue) and phi taxonomy comments; they explain most nontrivial behavior.

### `sources/graphics/mesa/src/compiler/nir/nir_dominance.c`
- **Purpose:** Computes immediate dominators, dominance frontier, dom-tree children, and dominance DFS indices.
- **Important symbols/config:** Cooper-Harvey-Kennedy algorithm (`intersect`, iterative `calc_dominance`), `calc_dom_frontier`, `calc_dom_children`, `nir_block_dominates`, debug dump helpers.
- **Dependencies:** `nir.h`, metadata precondition `nir_metadata_block_index`.
- **Integration role:** Canonical dominance metadata provider for SSA transforms, CFG analyses, and placement algorithms.
- **Risks:** Relies on consistent block indices/order and reachable/unreachable conventions (`dom_pre_index == UINT32_MAX` for unreachable).
- **Study notes:** Verify metadata lifecycle expectations (`nir_calc_dominance_impl` early-return vs recompute triggers).

### `sources/graphics/mesa/src/compiler/nir/nir_dominance_lca.c`
- **Purpose:** Fast lowest-common-ancestor queries on dominance tree via Euler tour + RMQ preprocessing.
- **Important symbols/config:** `nir_calc_dominance_lca_impl`, `generate_euler_tour`, `dom_lca_representative`, `nir_dominance_lca`.
- **Dependencies:** `nir.h`, `range_minimum_query_*` utilities, precomputed dominance + block index metadata.
- **Integration role:** Accelerates repeated dominance LCA lookups in passes that need common-dominator placement.
- **Risks:** Assumes dominance metadata correctness and reachable-block handling; Euler tour sizing/resizing must stay consistent with `impl->num_blocks`.
- **Study notes:** The representative index ties to `dom_pre_index - 1`; that contract is key for query correctness.

### `sources/graphics/mesa/src/compiler/nir/nir_downgrade_pls_vars.c`
- **Purpose:** Reclassifies pixel-local-storage inout vars into in/out/inout based on actual deref usage, then removes unused vars.
- **Important symbols/config:** Two-pass intrinsic scans (`update_pls_var_mode`, `propagate_pls_var_mode`), mode reset from `nir_var_mem_pixel_local_inout` to `0`, deref-path mode propagation.
- **Dependencies:** `nir.h`, `nir_builder.h`, `nir_deref.h`.
- **Integration role:** Cleanup/precision pass to avoid unnecessary inout semantics before IO-temporary lowering.
- **Risks:** Ordering-sensitive (must run before `nir_lower_io_vars_to_temporaries`, ideally after DCE); mode `0` is temporary sentinel and must be fully resolved.
- **Study notes:** Confirm pass placement in pipeline; correctness depends on observing final load/store/copy patterns.

### `sources/graphics/mesa/src/compiler/nir/nir_fixup_is_exported.c`
- **Purpose:** Fixes OpenCL wrapper/real-function export flags after clang/LLVM/SPIR-V translation quirks.
- **Important symbols/config:** Detect shadowed function names via sets; for shadowed names export entrypoints only; for non-shadowed also force `is_exported |= is_entrypoint`; unexport `_`-prefixed escape-hatch functions.
- **Dependencies:** `nir.h`, Mesa set/hash helpers.
- **Integration role:** Keeps kernel metadata (e.g., workgroup size on wrappers) while enabling later inlining/removal of non-exported functions.
- **Risks:** Name-based heuristic could mis-handle unusual legitimate duplicates, but designed around known pipeline behavior.
- **Study notes:** Small but pipeline-critical for OpenCL function retention semantics.

### `sources/graphics/mesa/src/compiler/nir/nir_format_convert.c`
- **Purpose:** NIR builder helpers for packing/unpacking and converting pixel/vertex formats, including normalized/scaled/float/sRGB/special packed formats.
- **Important symbols/config:** Bitfield helpers (`mask`, `sign_extend`, pack/unpack int/bitcast), norm/scaled conversions, sRGB transforms, special formats (`R11G11B10F`, `R9G9B9E5`), generic `nir_format_unpack_rgba` / `nir_format_pack_rgba` using `util_format_description`.
- **Dependencies:** `nir_format_convert.h`, Gallium `util_format` descriptors, format math helpers.
- **Integration role:** Reusable conversion layer for drivers/lowering paths that must express format logic in NIR.
- **Risks:** Precision caveats (notably wide UNORM/SNORM with fp16/fp32), format-description assumptions (`PLAIN` layout, contiguous channel shifts), swizzle/type handling complexity.
- **Study notes:** Follow generic RGBA pack/unpack path after understanding special-format fast paths.

### `sources/graphics/mesa/src/compiler/nir/nir_format_convert.h`
- **Purpose:** Public interface and small inline helpers for bit shifts/mask-shifts plus format conversion function declarations.
- **Important symbols/config:** `nir_shift_imm`, `nir_shift`, `nir_mask_shift`, `nir_mask_shift_or`; declarations for all format conversion helpers.
- **Dependencies:** `nir_builder.h`, `util/format/u_formats.h`.
- **Integration role:** Header facade used by passes/backends needing format packing logic in NIR IR form.
- **Risks:** Shift helper semantics rely on signed shift direction convention; misuse can produce silent bit-layout bugs.
- **Study notes:** Inline helpers are building blocks for many pack/unpack routines; verify signed/unsigned shift intent at callsites.

