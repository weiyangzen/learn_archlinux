# Research: sources/graphics/mesa/src/compiler/nir/nir_lower_indirect_derefs_to_if_else_trees.c

Source group: `group-020863-7b543c77f482`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_goto_ifs.c`
- **Purpose:** Converts unstructured CFG (`goto_if`, arbitrary jumps) into structured NIR control flow (`if`/`loop`/`break`/`continue`/`return`).
- **Important symbols/config:** `struct path/path_fork/routes/strct_lvl`, `organize_levels`, `inside_outside`, `route_to[_cond]`, `loop_routing_start/end`, `nir_structurize`; debug gate `NIR_LOWER_GOTO_IFS_DEBUG`.
- **Dependencies:** Dominance metadata (`nir_metadata_dominance`), set/list utilities, NIR builder CF APIs, phi lowering/repair (`nir_lower_phis_to_regs_block`, `nir_repair_ssa_impl`).
- **Integration role:** Major canonicalization pass before later structured-control assumptions; ends with `nir_lower_continue_constructs`.
- **Risks:** High algorithmic complexity and many invariants/asserts around irreducible CFG and loop backup routing; non-trivial correctness surface for nested loops and mixed break/continue routes.
- **Study notes:** Determinism is explicitly handled via sorted block arrays before building fork trees. Track how helper path vars (`path_select`, `path_conditional`, `path_break`, `path_continue`) encode route selection.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_gs_intrinsics.c`
- **Purpose:** Rewrites GS `emit_vertex/end_primitive` intrinsics into counter-aware forms and appends final `set_vertex_and_primitive_count`.
- **Important symbols/config:** `struct state`, flags `nir_lower_gs_intrinsics_*`, `rewrite_emit_vertex`, `rewrite_end_primitive`, `append_set_vertex_and_primitive_count`, incomplete-primitive handling.
- **Dependencies:** GS shader info (`vertices_out`, `active_stream_mask`, primitive type), NIR builder intrinsics, XFB stream constants.
- **Integration role:** Supplies explicit vertex/primitive accounting required by drivers/backends for bounds safety and output addressing.
- **Risks:** Counter init semantics are subtle (`primitive_count` starts at 1 here); overwrite-incomplete logic can intentionally reuse vertex indices and depends on backend overwrite behavior.
- **Study notes:** Points primitive path is special-cased aggressively (disables several counters). Per-stream vs shared-counter mode is central for interpreting generated vars.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_halt_to_return.c`
- **Purpose:** Minimal pass converting `nir_jump_halt` to `nir_jump_return`.
- **Important symbols/config:** `pass()` callback over instructions; `nir_shader_instructions_pass(..., nir_metadata_all, ...)`.
- **Dependencies:** Jump instruction typing only.
- **Integration role:** Normalizes control-flow termination to common return semantics for later passes/backends.
- **Risks:** Low; semantic equivalence depends on target expecting halt/return interchangeability.
- **Study notes:** Good example of tiny instruction-rewrite pass pattern in NIR.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_helper_writes.c`
- **Purpose:** Predicates memory side-effecting ops in fragment helper invocations so helper lanes do not modify memory.
- **Important symbols/config:** `lower_plain_stores` toggle; handles atomics always, plain stores optionally; uses `nir_is_helper_invocation`.
- **Dependencies:** Fragment-stage semantics, intrinsic metadata (`has_dest`), SSA/phi rewrites.
- **Integration role:** Enforces API/spec helper-invocation side-effect rules after transformations like `demote`.
- **Risks:** Phi repair is delicate (`nir_def_rewrite_uses` + manual phi source fixup). Incorrect placement can break dominance/SSA.
- **Study notes:** Return values for helper-thread atomics are intentionally `undef`, matching spec freedom.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_idiv.c`
- **Purpose:** Lowers integer div/mod/rem (<=32-bit) to arithmetic sequences better supported by hardware.
- **Important symbols/config:** `emit_udiv`, `emit_idiv`, `convert_instr_small`, options `allow_fp16`.
- **Dependencies:** NIR ALU ops incl. `umul_high`, conversion ops, builder exact-math flag (`nir_fp_exact`).
- **Integration role:** Replaces expensive/unsupported native integer division ops with portable lowered forms.
- **Risks:** Numerical edge cases (sign/mod semantics, rounding behavior) are subtle; small-bit-size FP reciprocal trick relies on proven correction step.
- **Study notes:** 16-bit path uses reciprocal adjustment (`+1` to mantissa domain) and then sign/mod correction to match NIR constant-fold semantics.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_image.c`
- **Purpose:** Misc image intrinsic lowering: cube-size adjustment, FMASK-based MSAA sample remap, and optional sample-count simplification.
- **Important symbols/config:** `nir_lower_image_options` flags: `lower_cube_size`, `lower_to_fragment_mask_load_amd`, `lower_image_samples_to_one`; access flag `ACCESS_FMASK_LOWERED_AMD`.
- **Dependencies:** Image intrinsic families (image/deref/bindless/heap), AMD-specific fragment-mask intrinsics, format/access metadata.
- **Integration role:** Bridges generic image operations to backend/architecture expectations, especially AMD EQAA/FMACK behavior.
- **Risks:** Rewriting src indices and marking lowered state must be exact to avoid double-lowering or wrong sample fetch.
- **Study notes:** FMASK extraction intentionally reads 3 bits so encoded value `8` maps safely to a valid sample index.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_image_atomics_to_global.c`
- **Purpose:** Converts image atomics into `*_texel_address` + global atomics when direct image atomic path is unnecessary.
- **Important symbols/config:** `lower_state.filter`, intrinsic family switch macro, synthetic format for `PIPE_FORMAT_NONE`.
- **Dependencies:** util format helpers (`util_format_get_array`), atomic op type inference, image texel-address intrinsics.
- **Integration role:** Enables backends to reuse global-atomic machinery with explicit address computation.
- **Risks:** Correct format/type synthesis is crucial for address math; wrong bit-size/type pairing corrupts accesses.
- **Study notes:** Pass sets `shader->info.use_lowered_image_to_global` as a pipeline-visible marker.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_indirect_derefs_to_if_else_trees.c`
- **Purpose:** Lowers indirect array deref load/store/interp operations into binary-search if/else trees of direct derefs.
- **Important symbols/config:** `emit_indirect_load_store_deref`, `lower_indirect_derefs_block`, `max_lower_array_len`, mode/var filters.
- **Dependencies:** Deref path traversal/building, GLSL type lengths, NIR intrinsic cloning and SSA rewrites.
- **Integration role:** Fallback for hardware/drivers lacking indirect deref support in selected variable modes.
- **Risks:** Code size explosion for large arrays; compact-array exception logic is important for mesh/ClipDistance performance.
- **Study notes:** Tree is balanced (`mid`) rather than linear ladder, reducing branch depth.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_input_attachments.c`
- **Purpose:** Lowers subpass input image deref loads/fetch ops to explicit texture fetches with computed framebuffer coords/layer.
- **Important symbols/config:** `nir_input_attachment_options`, `load_frag_coord`, `load_coord`, `try_lower_input_load`, `try_lower_input_texop`.
- **Dependencies:** FS-only semantics, tex instruction construction (`txf`/`txf_ms`), optional IR3 GMEM coordinate sources.
- **Integration role:** Converts input-attachment abstraction into standard texture sampling path usable by backends.
- **Risks:** Coordinate/layer selection options (`use_view_id_for_layer`, GMEM masks) are platform-sensitive; sparse result packing must match intrinsic ABI.
- **Study notes:** Handles both intrinsic loads and AMD fragment fetch texops.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_int64.c`
- **Purpose:** Comprehensive lowering framework for 64-bit integer ALU and selected subgroup intrinsics based on compiler option bits.
- **Important symbols/config:** `nir_lower_int64_op_to_options_mask`, many `lower_*64` helpers, macros `COND_LOWER_*`, subgroup split helpers.
- **Dependencies:** Extensive NIR arithmetic/bit ops, pack/unpack 64<->2x32, shader compiler options, subgroup intrinsic metadata.
- **Integration role:** Central compatibility layer when target lacks native i64 ops or some i64 subgroup features.
- **Risks:** Very large correctness surface (division, shifts, float conversions, rounding, carry/borrow, sign rules). Performance can degrade if many ops lowered late.
- **Study notes:** Includes targeted entrypoint `nir_lower_int64_float_conversions` for coordinated scheduling with double lowering.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_int_to_float.c`
- **Purpose:** Reinterprets integer ALU workflow as float ALU where legal, rewriting ops and integer constants/types accordingly.
- **Important symbols/config:** Type gathering (`nir_gather_types`), `lower_alu_instr`, ffloor-pattern recognition (`check_for_lowered_ffloor`).
- **Dependencies:** SSA def indexing/type bitsets, ALU opcode remapping, optional `lower_fdiv` path.
- **Integration role:** Supports targets/pipelines that represent integer-like behavior through float ops.
- **Risks:** Correctness tied to pattern recognition and trunc/floor semantics; boolean-bit-size handling must avoid accidental lowering.
- **Study notes:** Includes defensive asserts ensuring non-ALU instruction defs are not unexpectedly typed as int.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_interpolation.c`
- **Purpose:** Lowers `load_interpolated_input` into `load_fs_input_interp_deltas` + FMA math for selected barycentric modes.
- **Important symbols/config:** `nir_lower_interpolation_options` bitmask per barycentric source kind; preserves `VARYING_SLOT_POS`.
- **Dependencies:** FS interpolation semantics, barycentric intrinsics, io semantics propagation.
- **Integration role:** Makes interpolation explicit and backend-friendly where dedicated interpolated-input intrinsic isn’t desired.
- **Risks:** Must preserve interpolation mode behavior (smooth vs noperspective, sample/offset/centroid distinctions).
- **Study notes:** Computation is `ad.x + ad.y*j + ad.z*i` using weak FMA sequence.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_io.c`
- **Purpose:** Core IO lowering from deref-based loads/stores/interpolate-at to explicit IO intrinsics with offsets, semantics, and metadata.
- **Important symbols/config:** `lower_io_state`, `nir_is_arrayed_io`, `get_io_offset`, `emit_load/store`, `lower_load/store/interpolate_at`, numerous helper query APIs (`nir_get_io_*_src_number`), orchestration `nir_lower_io_passes`.
- **Dependencies:** Deref/path/type-size logic, stage-specific IO semantics, builder/intrinsic metadata fields (base/range/component/access/io_semantics/xfb), many subsequent NIR passes.
- **Integration role:** Foundational normalization pass for cross-stage varying IO and driver-managed uniform IO; supplies canonical intrinsic forms for later optimization/backend codegen.
- **Risks:** Extremely high coupling to stage rules (per-vertex/per-view/per-primitive), 64-bit split policies, compact view index handling, and offset-shift math.
- **Study notes:** `nir_lower_io_passes` is a pipeline recipe, not just one transform; read this function first to understand intended pass order and invariants.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_io_array_vars_to_elements.c`
- **Purpose:** Splits direct-indexed array/matrix IO variables into per-element variables to expose dead-element elimination opportunities.
- **Important symbols/config:** Indirect-mask discovery (`create_indirects_mask`), `lower_array`, `get_array_elements`, producer/consumer paired API.
- **Dependencies:** Deref offset walking, variable cloning/location adjustment, shader variable list mutation.
- **Integration role:** Cross-stage interface optimization pass, often before/around linking-style cleanup.
- **Risks:** Must avoid splitting indirect-indexed locations and special cases (compact, per-view, builtins, always-active IO); wrong splitting breaks location/xfb mapping.
- **Study notes:** Supports matrix column splitting; struct splitting intentionally not implemented.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_io_indirect_loads.c`
- **Purpose:** Lowers indirect slot-indexed IO loads to temp-array indexed loads by materializing direct per-slot loads.
- **Important symbols/config:** `var_info`, `lower_io_indir_loads_state`, `gather_indirect_inputs`, `lower_load`, compact handling.
- **Dependencies:** Requires IO intrinsics already lowered; uses IO semantics (`location`, `num_slots`, `high_dvec2/high_16bits`) and local vars.
- **Integration role:** Targeted fallback when indirect input/output slot access is unsupported (inputs in VS..FS, TCS outputs).
- **Risks:** Can increase prolog code/temps; interpolation and TCS-output cases intentionally reload in-place to preserve semantics.
- **Study notes:** Component-use tracking (`first_comp/last_comp`) narrows preloaded data for inputs loaded at function entry.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_io_to_scalar.c`
- **Purpose:** Scalarizes multi-component IO/memory load/store intrinsics into per-channel operations.
- **Important symbols/config:** `lower_load_input_to_scalar`, `lower_store_output_to_scalar`, generic load/store scalarizers, `nir_io_offset_iadd`/`nir_set_io_offset` usage.
- **Dependencies:** Intrinsic metadata copy and per-component semantic adjustments (including GS streams and XFB subcomponent info).
- **Integration role:** Improves backend matching and enables finer-grained DCE/CSE/scheduling.
- **Risks:** Must preserve alignment, write masks, component remapping, 64-bit split behavior; dropping channels incorrectly can lose required outputs.
- **Study notes:** Includes filter callback path so drivers can scalarize selectively by intrinsic.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_io_vars_to_scalar.c`
- **Purpose:** Early-stage scalarization at deref-variable level (before `nir_lower_io`), by cloning per-channel variables and rewriting deref intrinsics.
- **Important symbols/config:** `get_channel_variables`, `clone_deref_array`, `lower_load_to_scalar_early`, `lower_store_output_to_scalar_early`.
- **Dependencies:** Variable cloning/list management, deref-chain reconstruction, intrinsic rewrite for load/store/interpolate-at deref ops.
- **Integration role:** Alternative/preceding scalarization strategy that can expose variable-level optimization earlier than intrinsic scalarization.
- **Risks:** Limited scope (no patch vars, no 64-bit, no matrices/structs); must maintain correct location fractions and deref indexing.
- **Study notes:** Cleans old variables and dead derefs after rewrite, similar to array-to-elements pass cleanup pattern.

