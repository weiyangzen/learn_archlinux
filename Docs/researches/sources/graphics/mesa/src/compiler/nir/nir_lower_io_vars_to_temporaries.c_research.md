# Research: sources/graphics/mesa/src/compiler/nir/nir_lower_io_vars_to_temporaries.c

Source group: `group-020864-2b1ec9cc7846`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_lower_io_vars_to_temporaries.c`
- **Purpose:** Rewrites shader IO variables into shadow temporaries plus explicit copy points, eliminating indirect input/output access and centralizing IO reads/writes.
- **Important symbols/config:** `lower_io_state`, `emit_copies`, `create_shadow_temp`, `fixup_interpolation*`, `nir_lower_io_vars_to_temporaries(shader, entrypoint, modes)`.
- **Dependencies:** NIR deref/builder APIs, exec lists, hash table (`input_map`), stage-specific logic (VS/TES/GS/FS), GLSL type slot helpers.
- **Integration role:** Common normalization pass before backends/passes that require direct, structured IO behavior (single read/write points).
- **Risks:** Complex GS stream handling and FS `interp_deref_at_*` fixup are correctness-sensitive; mishandling read-only/fb_fetch/PLS semantics can silently break IO behavior.
- **Study notes:** Focus on when copies are emitted (entry, exits, `emit_vertex`) and why fragment interpolation must be re-emitted for indirect array derefs.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_lower_is_helper_invocation.c`
- **Purpose:** Emulates `is_helper_invocation` tracking on hardware without native “demoted helper” query support.
- **Important symbols/config:** `lower_load_and_store_is_helper`, `has_is_helper_invocation`, `nir_lower_is_helper_invocation`; local var `gl_IsHelperInvocationEXT`.
- **Dependencies:** Fragment-stage only; uses `demote`/`demote_if` intrinsics and optional `lower_helper_invocation` shader option path.
- **Integration role:** Ensures spec-compatible helper semantics across demotion instructions.
- **Risks:** If the pass is skipped while `is_helper_invocation` is used, behavior diverges from spec in demoted lanes.
- **Study notes:** Initialization is `started_as_helper`; each demote updates the tracked flag before instruction execution.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_lower_load_const_to_scalar.c`
- **Purpose:** Splits vector `load_const` into scalar constants and reconstructs vectors.
- **Important symbols/config:** `lower_load_const_instr_scalar`, `nir_lower_load_const_to_scalar_impl`.
- **Dependencies:** NIR builder, load_const instruction creation, vec reconstruction.
- **Integration role:** Enables better CSE and scalar optimization pipelines after `nir_lower_alu_to_scalar`.
- **Risks:** Temporarily increases instruction count; relies on follow-up opts to clean up.
- **Study notes:** Only affects `num_components > 1`; metadata updated as control-flow progress.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_lower_locals_to_regs.c`
- **Purpose:** Converts local temporary deref loads/stores into register intrinsics.
- **Important symbols/config:** `locals_to_regs_state`, `hash_deref`/`derefs_equal` (arrays hash-equal ignoring index), `get_deref_reg_location`, `nir_lower_locals_to_regs`.
- **Dependencies:** NIR reg intrinsics, deref walking, xxhash, dominance metadata.
- **Integration role:** Late lowering of local memory abstractions into explicit register accesses for backends expecting reg-style IR.
- **Risks:** Array-index collapsing behavior is subtle; OOB handling (zero on load, drop on store) is semantic policy that must match expectations.
- **Study notes:** Booleans are widened to `bool_bitsize`; indirect index accumulation is a key part to read closely.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_lower_mediump.c`
- **Purpose:** Comprehensive mediump/lowp lowering and 16-bit optimization for IO, variables, and tex/image paths.
- **Important symbols/config:** `nir_lower_mediump_io`, `nir_clear_mediump_io_flag`, `nir_lower_mediump_vars`, `nir_legalize_16bit_sampler_srcs`, `nir_opt_16bit_tex_image`.
- **Dependencies:** IO semantics (`medium_precision`), GLSL precision/types, texture/image intrinsic typing, float-control rounding modes.
- **Integration role:** Bridges high-level precision qualifiers to hardware-friendly 16-bit dataflow while preserving correctness constraints.
- **Risks:** Rounding/saturation constraints and mixed signedness logic are easy to get wrong; atomic exclusions are critical (`no_lower_set`).
- **Study notes:** This file is a mini-framework; study each sub-pass separately (IO lowering, var lowering, sampler src legalization, tex/image 16-bit opts).

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_lower_mem_access_bit_sizes.c`
- **Purpose:** Rewrites memory load/store widths/alignment into hardware-supported chunked accesses via callback policy.
- **Important symbols/config:** `dup_mem_intrinsic`, `lower_mem_load`, `lower_mem_store`, shift helpers, `nir_lower_mem_access_bit_sizes(options)`.
- **Dependencies:** Intrinsic metadata (`nir_intrinsic_infos`), io-offset helpers, access qualifiers, bit extraction/packing, optional unaligned-store-to-atomics path.
- **Integration role:** Central adaptation layer between abstract memory ops and backend-specific legal memory transaction shapes.
- **Risks:** Chunking logic is intricate; unaligned write fallback via atomics changes performance/ordering assumptions and must be explicitly allowed.
- **Study notes:** Callback contract drives behavior; verify requested `{num_components, bit_size, align}` constraints and offset-shift assumptions.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_lower_memcpy.c`
- **Purpose:** Lowers `memcpy_deref` intrinsic into explicit load/store sequences.
- **Important symbols/config:** `copy_type_for_byte_size`, `lower_memcpy_impl`, constant-size fast path vs dynamic-size byte loop.
- **Dependencies:** Deref cast/ptr-as-array builders, CL size/alignment helpers, loop construction.
- **Integration role:** Eliminates high-level memcpy intrinsic so later passes/backend see primitive memory ops only.
- **Risks:** Dynamic memcpy becomes byte-wise loop (potentially expensive); correctness depends on pointer/deref cast bit-sizes.
- **Study notes:** Constant-size path greedily emits largest power-of-two chunks up to 16B.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_lower_memory_model.c`
- **Purpose:** Lowers barrier make-visible/make-available semantics into `ACCESS_COHERENT` flags on memory ops.
- **Important symbols/config:** `visit_instr`, `lower_make_visible`, `lower_make_available`, `get_intrinsic_info`.
- **Dependencies:** CF tree recursion (including loops/ifs), memory semantics bits, access qualifiers and modes.
- **Integration role:** Converts abstract memory-model annotations into per-access coherence markings suitable for hardware/backends.
- **Risks:** Conservative/incorrect mode propagation across control flow could over/under-apply coherency.
- **Study notes:** Two directional passes: forward for visibility, reverse for availability.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_lower_multiview.c`
- **Purpose:** Lowers multiview by wrapping the shader body in a loop over active views and rewriting per-view outputs.
- **Important symbols/config:** `nir_can_lower_multiview`, `nir_lower_multiview`, checks for memory writes and `load_view_index` usage constraints.
- **Dependencies:** Shader cloning/cleanup for eligibility test, control-flow surgery (`nir_cf_list_extract/reinsert`), per-view output arrays.
- **Integration role:** Enables single invocation to emit multiple view outputs on hardware with multiview-style support.
- **Risks:** Assumes prior lowering (no output `load_deref`, no `copy_deref`); wrong eligibility can break side effects.
- **Study notes:** Array index is compacted active-view index, not raw `gl_ViewIndex`.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_lower_non_uniform_access.c`
- **Purpose:** Lowers non-uniform resource access by serializing accesses in subgroup loops using `read_first_invocation` comparisons.
- **Important symbols/config:** `nu_state`, `nu_handle*`, grouping key (`nu_handle_key`), `add_non_uniform_instr`, pass entry `nir_lower_non_uniform_access`.
- **Dependencies:** instr/block indices metadata, hash table + dynarray grouping, texture/intrinsic-specific access classification.
- **Integration role:** Makes resource accesses dynamically uniform where hardware requires it.
- **Risks:** Loop insertion and instruction motion are delicate; grouping/barrier logic must preserve dominance and ordering constraints.
- **Study notes:** The pass clears `ACCESS_NON_UNIFORM` and rewrites handles to first-invocation values inside generated loops.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_lower_packing.c`
- **Purpose:** Lowers pack/unpack ALU ops into split pack/unpack primitives or bitwise sequences.
- **Important symbols/config:** `lower_pack_instr`, per-op lowering helpers for 64↔32, 32↔16, 32↔8, `skip_lower_packing_ops`.
- **Dependencies:** Shader options (`has_pack_32_4x8`, `lower_extract_byte`, skip mask), NIR ALU builder ops.
- **Integration role:** Removes high-level packing ops unsupported by some backends.
- **Risks:** Byte extract path choice matters if algebraic opts won’t run later.
- **Study notes:** 8-bit paths have two codegen styles depending on driver capabilities/ordering of optimization passes.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_lower_passthrough_edgeflags.c`
- **Purpose:** Inserts VS input→output passthrough for edge flags.
- **Important symbols/config:** `lower_impl`, `nir_lower_passthrough_edgeflags`; updates `shader->info.vs.needs_edge_flag`.
- **Dependencies:** Requires vertex stage and IO-lowered shader; relies on input/output count and bitmask invariants.
- **Integration role:** Compatibility pass for pipelines/backends expecting explicit edge flag varyings.
- **Risks:** Assumes edge flag is appended as last IO slot; invalid counts would mis-base loads/stores.
- **Study notes:** Very targeted pass; easy to audit end-to-end.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_lower_patch_vertices.c`
- **Purpose:** Lowers `load_patch_vertices_in` to constant or state uniform.
- **Important symbols/config:** `nir_lower_patch_vertices(static_count, uniform_state_tokens)`, helper `make_uniform`.
- **Dependencies:** Runs after system-value lowering; uses state variable naming (`gl_` prefix) for slot handling.
- **Integration role:** Resolves TES patch vertex count source for hardware paths lacking direct system intrinsic.
- **Risks:** If neither static count nor tokens provided, pass no-ops by design.
- **Study notes:** Static count takes precedence over uniform load.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_lower_phis_to_scalar.c`
- **Purpose:** Splits vector PHI nodes into smaller/scalar PHIs when beneficial.
- **Important symbols/config:** `is_phi_src_scalarizable`, default callback `should_lower_phi`, `nir_lower_phis_to_scalar`, `nir_lower_all_phis_to_scalar`.
- **Dependencies:** SSA/phi manipulation, component extraction (`nir_channels`), vector rebuild with `nir_vec_scalars`.
- **Integration role:** Improves scalar backends and can reduce spill pressure in specific producer patterns.
- **Risks:** Over-scalarization can introduce hard-to-coalesce moves; heuristics intentionally conservative.
- **Study notes:** Continue-block PHI chaining behavior is explicitly handled (`nir_block_ends_in_continue`).

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_lower_pntc_ytransform.c`
- **Purpose:** Applies Y-flip/origin transform to `gl_PointCoord` in FS.
- **Important symbols/config:** `lower_pntc_ytransform_state`, `get_pntc_transform`, `lower_load_pointcoord`.
- **Dependencies:** Requires `shader->options->lower_wpos_pntc`; uses hidden state uniform `gl_PntcYTransform`.
- **Integration role:** Corrects point coordinate convention differences (origin + framebuffer flip).
- **Risks:** Must correctly handle component-only loads and both system-value and interpolated-input forms.
- **Study notes:** Transformation is affine (`y * scale + offset`) via `ffma`.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_lower_point_size.c`
- **Purpose:** Clamps output `gl_PointSize` and can inject default point size when absent.
- **Important symbols/config:** `nir_lower_point_size(min,max)`, `nir_lower_default_point_size`.
- **Dependencies:** Non-FS/non-CS stages; identifies point-size stores via location semantics or deref var location.
- **Integration role:** Enforces GL/GLES/Vulkan maintenance semantics where hardware doesn’t auto-clamp/auto-write.
- **Risks:** Clamp bounds must be validated; only applies if writes are float and correctly identified.
- **Study notes:** Default-write path updates `outputs_written` bitmask.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_lower_point_smooth.c`
- **Purpose:** Implements point smoothing by alpha coverage derived from `gl_PointCoord` distance to center.
- **Important symbols/config:** `lower_point_smooth`, `find_any_used_barycentrics`, option `set_barycentrics`.
- **Dependencies:** FS only; uses derivatives, point coord helper (`nir_load_point_coord_maybe_flipped`), discard.
- **Integration role:** Software-style anti-aliased round point rendering when fixed-function/hardware path is absent.
- **Risks:** Injected `discard` and derivative use can affect control flow/perf; assumes 4-component float color outputs.
- **Study notes:** Reuses existing barycentric mode when possible for hardware efficiency.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_lower_poly_line_smooth.c`
- **Purpose:** Modulates alpha for polygon/line smoothing using sample coverage.
- **Important symbols/config:** `lower_polylinesmooth`, `nir_lower_poly_line_smooth(shader, num_samples)`.
- **Dependencies:** FS `store_output` for first color target, sample mask input, smooth-enable system load.
- **Integration role:** Emulates smoothing via alpha scaling rather than geometry edge equations.
- **Risks:** Only touches first color output; depends on correct sample-count parameter.
- **Study notes:** Alpha rewrite is conditional (`smooth_enabled`) to keep dynamic enable behavior.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_lower_printf.c`
- **Purpose:** Lowers shader `printf`/`printf_abort` intrinsics to writes into a global printf buffer protocol.
- **Important symbols/config:** `lower_printf_intrin`, `nir_lower_printf(options)`, helper debug APIs `nir_printf_fmt*`.
- **Dependencies:** Global atomic offset allocation, buffer address/size system intrinsics, format metadata hashing (`u_printf_*`).
- **Integration role:** Provides portable shader-side diagnostics and abort signaling.
- **Risks:** Buffer overflow handling is explicit but lossy (`-1`); ABI/layout assumptions must match runtime consumer.
- **Study notes:** `printf_abort` sets aborted flag then emits `halt` via wrapped control flow insertion.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_lower_readonly_images_to_tex.c`
- **Purpose:** Rewrites read-only image deref operations to texture operations.
- **Important symbols/config:** `lower_readonly_image_instr_intrinsic`, `replace_image_type_with_texture`, `nir_lower_readonly_images_to_tex(shader, per_variable)`.
- **Dependencies:** Image access qualifiers (`ACCESS_NON_WRITEABLE`), tex instruction construction, optional per-variable type/mode mutation.
- **Integration role:** Lets image reads/queries use texture hardware path where legal.
- **Risks:** `per_variable` mode mutates variable/deref types; unsuitable for OpenCL void image type constraints (documented in comment).
- **Study notes:** Covers load/size/levels/samples; also fixes existing texture deref sources when per-variable conversion is active.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_lower_reg_intrinsics_to_ssa.c`
- **Purpose:** Converts plain `decl_reg/load_reg/store_reg` intrinsic-based register SSA values into true SSA with phi insertion.
- **Important symbols/config:** `should_lower_reg`, `setup_reg`, `rewrite_load`, `rewrite_store`, `nir_phi_builder`.
- **Dependencies:** Dominance + block indices + SSA indexing metadata, phi builder framework.
- **Integration role:** Removes explicit reg intrinsics for easier SSA optimization/backend lowering.
- **Risks:** Only handles non-array/non-packed regs (`num_array_elems == 0`); partial stores require correct write-mask merge.
- **Study notes:** Uses block-definition lattice per register value and removes now-dead decl/store/load intrinsics.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_lower_returns.c`
- **Purpose:** Lowers `return` jumps into control-flow predication and loop breaks with a synthetic return flag.
- **Important symbols/config:** `lower_returns_state`, recursive CF walkers (`lower_returns_in_*`), `predicate_following`.
- **Dependencies:** CF list extraction/reinsertion, phi repair, deref rematerialization, SSA repair.
- **Integration role:** Canonicalizes control flow for backends/passes that cannot handle arbitrary returns.
- **Risks:** Complex transformations around nested if/loop and unreachable blocks; metadata invalidation is broad (`nir_metadata_none` then repairs).
- **Study notes:** Runs `nir_opt_remove_phis` first to simplify single-source phis before introducing undef phi sources.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_lower_robust_access.c`
- **Purpose:** Implements robust buffer/image access guards by clamping/rewriting OOB accesses.
- **Important symbols/config:** `rewrite_offset`, `wrap_in_if`, `lower_image`, robust2 OOB value helper, pass entry `nir_lower_robust_access`.
- **Dependencies:** Size queries (`get_ssbo/ubo_size`, `image_size/samples`), intrinsic filter callback, format swizzle metadata.
- **Integration role:** Enforces robust access semantics (especially for GL-style paths) before backend codegen.
- **Risks:** Rewriting unguarded stores/atomics into conditionalized flow can affect performance/order; filter must be correct.
- **Study notes:** For robust image loads, missing components are synthesized per format swizzle (e.g., inserted `1` where required).

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_lower_sample_shading.c`
- **Purpose:** Forces per-sample interpolation setup when FS sample shading is enabled.
- **Important symbols/config:** `force_persample_shading`, `nir_lower_sample_shading`.
- **Dependencies:** FS stage flags (`uses_sample_shading`), input var flagging (`var->data.sample`), barycentric intrinsic substitution.
- **Integration role:** Ensures interpolants are sampled at sample frequency instead of pixel/centroid.
- **Risks:** Blind conversion of pixel/centroid barycentrics to sample can increase cost; assumes stage flags are authoritative.
- **Study notes:** Also sets shader-level `uses_sample_qualifier`.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_lower_samplers.c`
- **Purpose:** Lowers sampler/texture deref sources in tex instructions into base index + dynamic offset sources.
- **Important symbols/config:** `lower_tex_src_to_offset`, `lower_sampler`, `nir_lower_samplers`.
- **Dependencies:** Deref chain traversal, array flattening, binding base computation, tex src rewriting.
- **Integration role:** Converts high-level deref-based resource addressing into forms expected by many drivers/hardware interfaces.
- **Risks:** OOB deref indices are clamped to prevent invalid driver-state indexing; semantics depend on robust handling expectations.
- **Study notes:** Handles both texture and sampler deref paths independently and can remove src entirely for fully constant addressing.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_lower_scratch.c`
- **Purpose:** Spills selected function-temp deref vars (typically indirectly indexed) to scratch memory intrinsics.
- **Important symbols/config:** `nir_lower_vars_to_scratch_global`, `lower_load_store`, `only_used_for_load_store`, threshold helper path.
- **Dependencies:** Variable set selection callback, deref offset calculation via size/align callback, shader `scratch_size` allocator.
- **Integration role:** Escape hatch when register allocation/csel lowering is infeasible for large/indirect locals.
- **Risks:** Selection policy heavily impacts performance; requires derefs used only for load/store to stay transform-safe.
- **Study notes:** Variables marked for lowering have mode temporarily set to `0` and assigned deterministic scratch offsets later.

## FILE: `sources/graphics/mesa/src/compiler/nir/nir_lower_scratch_to_var.c`
- **Purpose:** “Unlowers” scratch intrinsics back to local array-variable accesses (stopgap for difficult deref optimization cases).
- **Important symbols/config:** `mem_access_cb` (forces 32-bit scalar scratch accesses), `lower_scratch_to_var`, cleanup optimization loop.
- **Dependencies:** First uses `nir_lower_mem_access_bit_sizes`; then function-local `scratch` array vars with load/store array helpers.
- **Integration role:** Converts scratch memory traffic into variable form so standard NIR optimizations can recover/registerize simpler patterns.
- **Risks:** Semantically sketchy for true multi-function call-stack scenarios (explicitly documented); currently pragmatic workaround.
- **Study notes:** Resets `nir->scratch_size` to zero after conversion and iteratively runs SSA/CF/algebraic/CSE/DCE cleanup passes.

