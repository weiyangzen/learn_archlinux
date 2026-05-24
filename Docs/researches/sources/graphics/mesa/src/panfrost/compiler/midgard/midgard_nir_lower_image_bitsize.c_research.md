# Research: sources/graphics/mesa/src/panfrost/compiler/midgard/midgard_nir_lower_image_bitsize.c

Source group: `group-021728-dcd87b987dc1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/panfrost/compiler/midgard/midgard_emit.c`
- **Purpose:** Final MIR-to-binary emission for Midgard bundles (ALU/LDST/TEX), including register words, instruction bodies, padding, and embedded constants.
- **Key symbols/config:** `emit_binary_bundle`, `emit_alu_bundle`, `emit_branch`, `mir_pack_swizzle*`, `mir_pack_ldst_mask`, `midgard_pack_ubo_index_imm`, `midgard_pack_varying_params`; quirk use via `MIDGARD_NO_OOO`.
- **Dependencies/integration:** Consumes scheduled bundles + RA-fixed indices; relies on `alu_opcode_props`, opcode/tag macros, NIR type sizes, and branch/block quadword counts.
- **Risks/study notes:** Dense bitfield packing (swizzle/mask/mod/inline-imm) is assert-heavy and easy to regress; branch offset/tag math is correctness-critical; OOO texture lookahead depends on dependency assumptions.

### `sources/graphics/mesa/src/panfrost/compiler/midgard/midgard_errata_lod.c`
- **Purpose:** NIR workaround for early Midgard LOD erratum: manually apply sampler `lod_bias`, `min_lod`, `max_lod` for `textureLod`.
- **Key symbols/config:** `midgard_nir_lod_errata`, `nir_lod_errata_instr`, `nir_load_sampler_lod_parameters`, `nir_texop_txl`.
- **Dependencies/integration:** Runs as a NIR texture pass before lower/backend emission; only touches explicit LOD tex ops.
- **Risks/study notes:** Explicit TODOs for indirect samplers/separate sampler objects; assumes `texture_index` path.

### `sources/graphics/mesa/src/panfrost/compiler/midgard/midgard_helper_invocations.c`
- **Purpose:** Computes helper invocation control bits for texture/derivative operations: `helper_terminate` and `helper_execute`.
- **Key symbols/config:** `mir_analyze_helper_terminate`, `mir_analyze_helper_requirements`, `mir_op_computes_derivatives`, block flags `helpers_in`.
- **Dependencies/integration:** CFG predecessor/successor traversal + temp bitsets; results consumed later in texture emission (`MIDGARD_PARTIAL_EXECUTION_*`).
- **Risks/study notes:** Two dataflow passes (forward/backward) must stay consistent with CFG mutations; correctness sensitive around loops/branching.

### `sources/graphics/mesa/src/panfrost/compiler/midgard/midgard_liveness.c`
- **Purpose:** Byte-granularity backward liveness analysis over MIR temps.
- **Key symbols/config:** `mir_compute_liveness`, `mir_liveness_ins_update`, `mir_is_live_after`, metadata bit `MIDGARD_METADATA_LIVENESS`.
- **Dependencies/integration:** Used by DCE, scheduler/pipeline promotion, RA interference, and other liveness queries.
- **Risks/study notes:** Must call invalidation after IR edits; per-byte masks are required for int8/int16 correctness.

### `sources/graphics/mesa/src/panfrost/compiler/midgard/midgard_nir.h`
- **Purpose:** Declares Midgard-specific NIR lowering/cleanup passes.
- **Key symbols/config:** `midgard_nir_lower_algebraic_*`, `midgard_nir_cancel_inot`, `midgard_nir_type_csel`, `midgard_nir_lower_image_bitsize`, `midgard_nir_lower_zs_store`.
- **Dependencies/integration:** Shared interface for NIR phase orchestration in Midgard backend.
- **Risks/study notes:** Header-only contract; pass ordering elsewhere is critical.

### `sources/graphics/mesa/src/panfrost/compiler/midgard/midgard_nir_algebraic.py`
- **Purpose:** Generates C algebraic-lowering passes for Midgard NIR.
- **Key symbols/config:** Rule sets `algebraic`, `algebraic_late`, `converts`, `constant_switch`, `cancel_inot`; emits three passes.
- **Dependencies/integration:** Uses `nir_algebraic` generator; output consumed by Midgard NIR pipeline.
- **Risks/study notes:** Conversion rule expansion is broad and easy to over/under-match; late pass canonicalization interacts with scheduler heuristics.

### `sources/graphics/mesa/src/panfrost/compiler/midgard/midgard_nir_lower_image_bitsize.c`
- **Purpose:** Forces image coordinate source (`src[1]`) to 16-bit for selected image intrinsics.
- **Key symbols/config:** `nir_lower_image_bitsize`, `midgard_nir_lower_image_bitsize`, intrinsics: load/store/texel_address.
- **Dependencies/integration:** NIR intrinsics pass prior to MIR lowering; uses builder rewrites.
- **Risks/study notes:** Narrow scope (only `src[1]`); assumes back-end expectation for coordinate bitsize.

### `sources/graphics/mesa/src/panfrost/compiler/midgard/midgard_nir_lower_writeout.c`
- **Purpose:** Merges color/depth/stencil/dual-source writes into Midgard combined writeout intrinsic, with sample-mask ordering handling.
- **Key symbols/config:** `midgard_nir_lower_zs_store`, `pan_nir_emit_combined_store`, `nir_intrinsic_store_combined_output_pan`, flags `MIR_WRITEOUT_*`.
- **Dependencies/integration:** Fragment-stage-only transform; removes/rewrites `store_output` intrinsics.
- **Risks/study notes:** Strong block-local assumptions (`assert` all related stores same block); early fragment tests path drops depth/stencil stores.

### `sources/graphics/mesa/src/panfrost/compiler/midgard/midgard_nir_type_csel.c`
- **Purpose:** Retypes `b32csel` to Midgard float-select variant when the SSA result is float-typed.
- **Key symbols/config:** `midgard_nir_type_csel`, `nir_gather_types`, replacement `nir_op_b32fcsel_mdg`.
- **Dependencies/integration:** Entry-point indexing/types collection + ALU pass.
- **Risks/study notes:** Relies on type propagation quality from NIR; only transforms specific opcode form.

### `sources/graphics/mesa/src/panfrost/compiler/midgard/midgard_ops.c`
- **Purpose:** Central opcode/tag property tables shared by compiler and disassembler.
- **Key symbols/config:** `alu_opcode_props`, `load_store_opcode_props`, `tex_opcode_props`, `midgard_tag_props`.
- **Dependencies/integration:** Queried by scheduler, emitter, printer, optimization passes, and helper macros.
- **Risks/study notes:** Single-source truth: incorrect props (units, flags, channel counts, quirks) can cascade into mis-scheduling or bad encoding.

### `sources/graphics/mesa/src/panfrost/compiler/midgard/midgard_ops.h`
- **Purpose:** Exposes opcode property tables + convenience predicates and typing helpers.
- **Key symbols/config:** `OP_IS_ATOMIC/STORE/...`, `midgard_is_integer_op`, `midgard_is_unsigned_op`, `midgard_is_integer_out_op`, `effective_writemask`.
- **Dependencies/integration:** Included across Midgard backend passes.
- **Risks/study notes:** Integer-op range checks and special-case lists must track `midgard_ops.c` definitions exactly.

### `sources/graphics/mesa/src/panfrost/compiler/midgard/midgard_opt_copy_prop.c`
- **Purpose:** SSA copy-propagation for trivial ALU moves, with swizzle composition.
- **Key symbols/config:** `midgard_opt_copy_prop`, `identity_swizzle`, `mir_rewrite_index_src_swizzle`.
- **Dependencies/integration:** Block pass that scans global users to reject contexts without full swizzle support (texture/ldst/branch special args).
- **Risks/study notes:** Conservative filtering avoids miscompile but can miss opportunities; global search per candidate is potentially expensive.

### `sources/graphics/mesa/src/panfrost/compiler/midgard/midgard_opt_dce.c`
- **Purpose:** SIMD-aware DCE: trims dead destination components by liveness and removes dead instructions/moves.
- **Key symbols/config:** `midgard_opt_dead_code_eliminate`, `midgard_opt_dead_move_eliminate`, `can_cull_mask`, `can_dce`.
- **Dependencies/integration:** Requires fresh liveness; respects side-effectful LDST/TEX and blend/writeout constraints.
- **Risks/study notes:** Mask rounding for sub-32-bit LDST is subtle; side-effect classification in opcode props is critical.

### `sources/graphics/mesa/src/panfrost/compiler/midgard/midgard_opt_perspective.c`
- **Purpose:** Recognizes open-coded perspective divide patterns and replaces with native LDST projection ops; optionally fuses into varying-load modifier.
- **Key symbols/config:** `midgard_opt_combine_projection`, `midgard_opt_varying_projection`, `midgard_varying_params` pack/unpack.
- **Dependencies/integration:** MIR pattern pass; depends on single-use checks and varying-load opcode classification.
- **Risks/study notes:** Heuristic-only (single use, source form, varying origin); strict swizzle/component constraints can reduce hit rate.

### `sources/graphics/mesa/src/panfrost/compiler/midgard/midgard_opt_prop.c`
- **Purpose:** Propagation/folding pass for source modifiers (`fmov`) and boolean invert patterns (`inot`), plus backward outmod sinking.
- **Key symbols/config:** `midgard_opt_prop_forward`, `try_fold_fmov_src`, `try_fold_inot`, outmod state lattice in backward pass.
- **Dependencies/integration:** Uses temp-count, swizzle composition, branch conditional inversion, and opcode/type checks.
- **Risks/study notes:** Backward phase mutates IR but does not currently mark `progress` true in shown code path; worth validating expected pass-driver behavior.

### `sources/graphics/mesa/src/panfrost/compiler/midgard/midgard_print.c`
- **Purpose:** Human-readable MIR printer for debugging passes/scheduling/RA.
- **Key symbols/config:** `mir_print_instruction/block/shader`, source/mask/swizzle/type/outmod formatting, branch/writeout formatting.
- **Dependencies/integration:** Reads opcode property names, constant printer, and MIR metadata (scheduled bundles vs linear block).
- **Risks/study notes:** Debug-only, but formatting logic encodes many backend assumptions; useful reference for operand interpretation.

### `sources/graphics/mesa/src/panfrost/compiler/midgard/midgard_print_constant.c`
- **Purpose:** Prints embedded constants with type- and op-aware interpretation (signed/unsigned/hex/float + modifiers).
- **Key symbols/config:** `mir_print_constant_component`, `mir_print_outmod`, `outmod_names_*`.
- **Dependencies/integration:** Used by MIR printer; depends on opcode typing helpers and reg modes.
- **Risks/study notes:** Integer/float interpretation hinges on opcode classification; half/shift/extend handling is subtle.

### `sources/graphics/mesa/src/panfrost/compiler/midgard/midgard_quirks.h`
- **Purpose:** Defines GPU-model quirk flags and model-to-quirk mapping.
- **Key symbols/config:** `MIDGARD_BROKEN_*`, `MIDGARD_NO_OOO`, `MIDGARD_INTERPIPE_REG_ALIASING`, `midgard_get_quirks`.
- **Dependencies/integration:** Consulted by NIR workaround selection, scheduler, emitter, RA constraints.
- **Risks/study notes:** Incorrect GPU ID mapping causes systemic misconfiguration; flags affect correctness, not only performance.

### `sources/graphics/mesa/src/panfrost/compiler/midgard/midgard_ra.c`
- **Purpose:** Full Midgard register allocation/spilling pipeline using LCRA with class constraints (work/ldst/tex in/out), interference, and iterative spill/demote loop.
- **Key symbols/config:** `lcra_state` + `lcra_*`, `allocate_registers`, `mir_compute_interference`, `mir_spill_register`, `mir_demote_uniforms`, `mir_ra`.
- **Dependencies/integration:** Requires scheduled MIR + liveness; integrates with quirks (`INTERPIPE_REG_ALIASING`), writeout ABI, blend constraints, TLS accounting.
- **Risks/study notes:** Highest-complexity module; class/offset/swizzle rewrites are fragile; spill loop bounded by 1000 iterations; blend spill path explicitly unimplemented.

### `sources/graphics/mesa/src/panfrost/compiler/midgard/midgard_ra_pipeline.c`
- **Purpose:** Pre-RA promotion of short-lived bundle-local values to pipeline registers `r24/r25`.
- **Key symbols/config:** `mir_create_pipeline_registers`, `mir_pipeline_ins`.
- **Dependencies/integration:** Runs after scheduling bundles, before main RA; uses `mir_is_live_after`.
- **Risks/study notes:** Requires exact intra-bundle read/write mask reasoning; incorrect promotion can create lifetime violations.

### `sources/graphics/mesa/src/panfrost/compiler/midgard/midgard_schedule.c`
- **Purpose:** Backward list scheduler that builds Midgard bundles (ALU/LDST/TEX), enforces dependencies, unit constraints, constants packing, and writeout/conditional coupling.
- **Key symbols/config:** `mir_create_dependency_graph`, `mir_choose_instruction`, `mir_schedule_alu/ldst/texture`, `schedule_block`, `midgard_schedule_program`.
- **Dependencies/integration:** Consumes unscheduled MIR; outputs bundle list/order + bundle IDs and quadword counts; precedes RA pipeline register pass and final emission.
- **Risks/study notes:** Heuristic scheduling strongly impacts pressure/spilling; many architecture-specific constraints (condition register, writeout same-bundle, LDST pairing) are correctness-sensitive.

### `sources/graphics/mesa/src/panfrost/compiler/midgard/mir.c`
- **Purpose:** Core MIR utilities: CFG edge wiring, SSA index rewriting, use-count helpers, mask/bytes conversions, live-read masks, and scheduled-bundle insertion helpers.
- **Key symbols/config:** `mir_rewrite_index*`, `mir_use_count/single_use`, `mir_bytemask*`, `mir_upper_override`, `mir_insert_instruction_*_scheduled`, `mir_compute_temp_count`.
- **Dependencies/integration:** Shared foundational helpers used by nearly all Midgard passes.
- **Risks/study notes:** Byte/component mask conversion functions are foundational; bugs here propagate into liveness, DCE, RA, and emission behavior.

### `sources/graphics/mesa/src/panfrost/compiler/midgard/mir_promote_uniforms.c`
- **Purpose:** Promotes pushable UBO loads to register-mapped uniforms using a pressure heuristic; rewrites MIR accordingly.
- **Key symbols/config:** `midgard_promote_uniforms`, `mir_analyze_ranges`, `mir_pick_ubo`, `mir_work_heuristic`, `mir_special_indices`.
- **Dependencies/integration:** Interacts with liveness estimates, push-uniform layout (`ctx->info->push`), and later RA via reduced instruction count vs reduced work-register space.
- **Risks/study notes:** Heuristic tradeoff (push more vs preserve work regs) can shift spill behavior; correctness depends on special-index move insertion and UBO mask tracking.

### `sources/graphics/mesa/src/panfrost/compiler/midgard/mir_squeeze.c`
- **Purpose:** Renumbers temporary indices densely, prioritizing texture destinations first to ease class-constrained RA on older GPUs.
- **Key symbols/config:** `mir_squeeze_index`, `find_or_allocate_temp`.
- **Dependencies/integration:** Used between lowering/optimization phases and RA iterations (especially after spilling/insertion).
- **Risks/study notes:** Must preserve fixed-register identities and blend special indices; ordering choice intentionally biases RA behavior.

### `sources/graphics/mesa/src/panfrost/compiler/midgard/nir_fuse_io_16.c`
- **Purpose:** Fuses `f2fmp` usage pattern into 16-bit interpolated-input loads for medium precision, then inserts widening back to f32.
- **Key symbols/config:** `nir_fuse_io_16`, `nir_src_is_f2fmp`.
- **Dependencies/integration:** NIR pass before backend lowering; relies on later algebraic opts to cancel redundant conversions.
- **Risks/study notes:** Strict validity checks (all uses are `f2fmp`, no `if` use, component constraints) prevent unsafe precision changes but limit applicability.

