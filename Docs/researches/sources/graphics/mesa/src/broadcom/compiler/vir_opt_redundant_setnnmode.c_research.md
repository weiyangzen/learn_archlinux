# Research: sources/graphics/mesa/src/broadcom/compiler/vir_opt_redundant_setnnmode.c

Source group: `group-020818-4051d4d884c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/broadcom/compiler/v3d_nir_lower_logic_ops.c`
- **Purpose**: Lowers fragment `store_output` logic ops into explicit NIR math because V3D lacks fixed-function logic-op hardware.
- **Important symbols/config**: `v3d_logicop()` (PIPE_LOGICOP mapping), `logicop_depends_on_dst_color()`, format-aware helpers (`v3d_get_format_swizzle_for_rt`, `v3d_emit_logic_op_unorm/raw`), `pack_unorm_rgb10a2`/`unpack_unorm_rgb10a2`, entry `v3d_nir_lower_logic_ops()`.
- **Dependencies**: NIR builder/format conversion, Gallium format helpers (`util_format_*`), FS key state (`c->fs_key->logicop_func`, RT formats, MSAA flags), TLB load/store intrinsics.
- **Integration role**: Invoked from FS early lowering in `vir.c` (`v3d_nir_lower_fs_early`), rewriting output stores before later NIR/VIR lowering.
- **Risks**: Format swizzle/bit-width masking mistakes can corrupt color channels; MSAA per-sample path is forced only for dst-dependent ops; unsupported/unknown logic op falls back to COPY after logging.
- **Study notes**: Focus on integer/unorm paths and why float/sRGB RTs are skipped; verify how `swap_rb` interaction is normalized via swizzle logic.

### `sources/graphics/mesa/src/broadcom/compiler/v3d_nir_lower_scratch.c`
- **Purpose**: Rewrites scratch load/store offsets so scratch addressing matches V3D per-channel cacheline layout.
- **Important symbols/config**: `v3d_nir_scratch_offset()` multiplies dword offset by `V3D_CHANNELS`; requires `align_mul >= 4`, `align_offset % 4 == 0`; pass entry `v3d_nir_lower_scratch()`.
- **Dependencies**: NIR intrinsic pass framework, IO offset helpers, `V3D_CHANNELS`, prior scalarization (`nir_lower_mem_access_bit_sizes` expectation).
- **Integration role**: Called in `v3d_attempt_compile()` after load/store bit-size lowering and before `nir_lower_pack`.
- **Risks**: Assumes 1-component scalarized scratch ops; misordered passes could violate assumptions and misaddress scratch.
- **Study notes**: Track relation to spill/fill addressing (`spill_offset` commentary) and verify subgroup/EIDX encoding expectations.

### `sources/graphics/mesa/src/broadcom/compiler/v3d_nir_lower_txf_ms.c`
- **Purpose**: Lowers `txf_ms` to `txf` by converting `(coord, sample)` into V3D’s 2x2 per-pixel sample layout coordinates.
- **Important symbols/config**: `v3d_nir_lower_txf_ms_instr()` computes `x = coord.x*2 + (sample&1)`, `y = coord.y*2 + ((sample>>1)&1)`; rewrites op to `nir_texop_txf`, dim to 2D.
- **Dependencies**: NIR tex instruction mutation APIs.
- **Integration role**: Always run in `v3d_attempt_compile()` via `NIR_PASS(_, c->s, v3d_nir_lower_txf_ms)`.
- **Risks**: Assumes specific MSAA layout mapping; incorrect array handling would break layered MS textures.
- **Study notes**: Compare with hardware texture layout docs and confirm sample index bit mapping for all sample counts used.

### `sources/graphics/mesa/src/broadcom/compiler/v3d_packing.c`
- **Purpose**: Small helper to toggle TMU config `unnormalized_coordinates` in packed parameter words.
- **Important symbols/config**: `v3d_pack_unnormalized_coordinates()`, uses `V3D42_TMU_CONFIG_PARAMETER_1_{unpack,pack}`; asserts device ver is 42 or 71.
- **Dependencies**: Generated packet pack headers (`v3d_packet_v42_pack.h`) and device info.
- **Integration role**: Utility layer for version-independent handling where packet layout is stable between v42 and v71.
- **Risks**: Version assertion is strict; future hw versions require explicit extension.
- **Study notes**: This is a compatibility shim; check callers for assumptions around sampler-rect and normalization modes.

### `sources/graphics/mesa/src/broadcom/compiler/v3d_tex.c`
- **Purpose**: Emits VIR/QPU TMU command streams for texture ops and image load/store/atomics, including config packing and FIFO/thread-pressure handling.
- **Important symbols/config**: `v3d_vir_emit_tex()`, `vir_tex_handle_srcs()`, `get_required_tex_tmu_writes()`, image path `v3d_vir_emit_image_load_store()`, TMU op mapping (`v3d_image_atomic_tmu_op`), FIFO safeguards (`ntq_tmu_fifo_overflow`, `ntq_flush_tmu`, `c->threads` reduction).
- **Dependencies**: NIR tex/intrinsic metadata, V3D packet structs P0/P1/P2, uniform emission (`vir_WRTMUC`), backend state (`sampler_is_32b`, stage flags, helper-invocation behavior).
- **Integration role**: Core backend emitter used after NIR-to-VIR conversion for all texture/image interactions.
- **Risks**: TMU write count misestimation can cause FIFO overflow/thread underutilization; conditional helper-mask handling in fragment stage is correctness-sensitive; packed config order (P0/P1/P2) is hardware-sensitive.
- **Study notes**: Read together with TMU pipeline/flush tracking code (`ntq_add_pending_tmu_flush`) to understand latency hiding and hazard management.

### `sources/graphics/mesa/src/broadcom/compiler/vir.c`
- **Purpose**: Main compiler orchestration and VIR core utilities: IR construction helpers, NIR pass pipeline, scheduling setup, strategy fallback loop, and final program data assembly.
- **Important symbols/config**: `v3d_compile()`, `v3d_attempt_compile()`, strategy table (`strategies[]`), skip logic (`skip_compile_strategy()`), optimization loop (`vir_optimize()`), pass hooks (logic-op/scratch/txf-ms/robustness/subgroups/scheduler), program data setters per stage.
- **Dependencies**: Broad NIR ecosystem, device info, many local lowering/optimization modules, register allocation and scheduling infrastructure.
- **Integration role**: Central entry point from driver-side shader compile path; everything else plugs into this file’s sequence and compile-state fields.
- **Risks**: Pass ordering is critical (many comments note hard dependencies); fallback heuristics may trade compile time vs runtime quality; robustness and helper-lane transformations can affect correctness if misordered.
- **Study notes**: Treat as the “control plane”; map each called pass to its source file and note pre/postconditions to understand why the order is fixed.

### `sources/graphics/mesa/src/broadcom/compiler/vir_dump.c`
- **Purpose**: Human-readable VIR/QPU dump utilities for debugging and shader-db introspection.
- **Important symbols/config**: `vir_dump_uniform()`, `vir_dump_inst()`, `vir_dump()`, stream wrappers `vir_dumpi()`/`vir_dumpe()`.
- **Dependencies**: Device opcode/name helpers, uniform metadata (`quniform_contents`), logging streams.
- **Integration role**: Diagnostic output during optimization and debugging; used by opt debug paths and developer tooling.
- **Risks**: Debug-only but can mislead if dump formatting falls out of sync with instruction semantics.
- **Study notes**: Useful for validating optimization effects (copy-prop, DCE, flags) against emitted instruction streams.

### `sources/graphics/mesa/src/broadcom/compiler/vir_live_variables.c`
- **Purpose**: Computes temp live intervals and block-level def/use/live sets for register allocation.
- **Important symbols/config**: `vir_setup_def_use()`, dataflow solvers (`vir_live_variables_dataflow`, `vir_live_variables_defin_defout_dataflow`), interval finalization `vir_compute_start_end()`, entry `vir_calculate_live_intervals()`.
- **Dependencies**: VIR CFG (`qblock` predecessors/successors), bitset utilities, compile state temp arrays.
- **Integration role**: Feeds register allocation and pressure analysis; supports spillability decisions and debug pressure output.
- **Risks**: Conditional/partial write tracking is heuristic and marked FIXME for pack/unpack; payload-register handling is subtle and architecture-version-dependent.
- **Study notes**: Pay attention to `def` vs `defout/defin` distinction; it is key to not over-extending liveness for conditional first writes.

### `sources/graphics/mesa/src/broadcom/compiler/vir_opt_alu.c`
- **Purpose**: Backend-specific ALU peephole optimization not reliably produced by generic NIR passes.
- **Important symbols/config**: `try_opt_extract_h16()` rewrites `fmov(shr(x,16).l)` into high-half unpack directly from `x`; pass entry `vir_opt_alu()`.
- **Dependencies**: Def-use map (`c->defs`), uniform load detection (`ldunif` with constant `0x10`), unpack field editing helpers.
- **Integration role**: Included in iterative `vir_optimize()` loop alongside copy-prop/DCE/etc.
- **Risks**: Pattern matcher assumes specific producer shape and constant source form; missing null checks on defs can be fragile.
- **Study notes**: Works best when paired with copy propagation and DCE so rewritten SHR chains are actually removed.

### `sources/graphics/mesa/src/broadcom/compiler/vir_opt_constant_alu.c`
- **Purpose**: Folds constant ALU ops into constant uniform loads plus MOV, reducing dynamic ALU work.
- **Important symbols/config**: `try_opt_constant_alu()`, `opt_constant_add()` supports `ADD` and `VFPACK`; accepts small-immediates or constant `ldunif` temps as operands.
- **Dependencies**: Uniform system (`vir_uniform_ui`), def tracking, half-float conversion helper.
- **Integration role**: Run inside `vir_optimize()` before small-immediates for better propagation opportunities (as documented).
- **Risks**: Limited opcode coverage; assumes no pack/condition side-effects before folding; extra uniform loads may shift pressure tradeoffs.
- **Study notes**: The pass’s effectiveness depends strongly on optimization ordering with copy-prop and small-immediate conversion.

### `sources/graphics/mesa/src/broadcom/compiler/vir_opt_copy_propagate.c`
- **Purpose**: Performs block-local + SSA-safe copy propagation over VIR MOV/FMOV defs.
- **Important symbols/config**: `is_copy_mov()`, `try_copy_prop()`, `apply_kills()`, pass entry `vir_opt_copy_propagate()`.
- **Dependencies**: Def table (`c->defs`), architecture-specific constraints (special regs/payload regs), unpack/pack semantics validation.
- **Integration role**: First pass in `vir_optimize()` loop; unlocks subsequent constant folding and dead code elimination.
- **Risks**: Conservative exclusions for magic/payload regs are correctness-critical; unpack composition logic is delicate.
- **Study notes**: Review ver42 vs ver71 source restrictions and why rf payload regs are excluded.

### `sources/graphics/mesa/src/broadcom/compiler/vir_opt_dead_code.c`
- **Purpose**: Eliminates dead VIR defs and redundant flag writes, with special handling for `ldunifa` sequences and multop/umul24 pairing.
- **Important symbols/config**: `vir_opt_dead_code()`, `check_first/last_ldunifa()`, `increment_unifa_address()`, `vir_dce_flags()`.
- **Dependencies**: Side-effect classifier (`vir_has_side_effects`), def map, block iteration utilities.
- **Integration role**: Core cleanup pass in `vir_optimize()` loop; shrinks IR and can reduce register pressure.
- **Risks**: `ldunifa` sequence rewriting is subtle and sequence-sensitive; improper removal could break uniform-address progression.
- **Study notes**: Inspect interaction with constant-ALU pass notes: DCE of ldunifa can create foldable constant address arithmetic.

### `sources/graphics/mesa/src/broadcom/compiler/vir_opt_redundant_flags.c`
- **Purpose**: Removes repeated PF flag-setting operations when equivalent and sources unchanged.
- **Important symbols/config**: `vir_opt_redundant_flags_block()`, equality check `vir_instr_flags_op_equal()`, source-clobber guard `vir_sources_modified()`.
- **Dependencies**: QPU flag fields, instruction source/dst tracking, device-version behavior across thread switches.
- **Integration role**: Early in `vir_optimize()` loop, reducing unnecessary flag traffic often emitted by nonuniform-control-flow masking.
- **Risks**: Over-aggressive elimination would break later flag consumers; code resets tracking on UF writes and certain non-ALU ops.
- **Study notes**: Version check around `thrsw` flag preservation is important historical hardware behavior.

### `sources/graphics/mesa/src/broadcom/compiler/vir_opt_redundant_setnnmode.c`
- **Purpose**: Removes duplicate `setnnmode` instructions inside a block when signedness mode is unchanged.
- **Important symbols/config**: `is_setnnmode_op()`, `vir_opt_redundant_setnnmode_block()`, modes UU/SU/US/SS.
- **Dependencies**: VIR instruction walking and removal utilities.
- **Integration role**: Late pass in `vir_optimize()` loop targeting dot-product setup redundancy.
- **Risks**: Block-local only; does not track cross-block mode state, so optimization is intentionally conservative.
- **Study notes**: Small, low-risk peephole introduced for newer compiler patterns (2026 copyright).

### `sources/graphics/mesa/src/broadcom/compiler/vir_opt_small_immediates.c`
- **Purpose**: Replaces constant `ldunif` temp operands with encoded small immediates when legal.
- **Important symbols/config**: `vir_opt_small_immediates()`, per-instruction immediate slot constraints (one immediate), signal compatibility via `v3d_qpu_sig_pack`.
- **Dependencies**: Uniform metadata (`QUNIFORM_CONSTANT`), small-immediate pack/unpack helpers, stage filtering.
- **Integration role**: Part of `vir_optimize()` loop; currently enabled only for fragment/compute because geometry showed regressions.
- **Risks**: Can increase instruction count/perf regressions on some stages; signal encoding constraints are architecture-specific.
- **Study notes**: Observe the deliberate stage gating and ordering comments in `vir_opt_constant_alu.c` to understand when this pass helps vs hurts.

