# Research: sources/graphics/mesa/src/intel/compiler/elk/elk_fs_dead_code_eliminate.cpp

Source group: `group-021495-49510fa5d123`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_fs.h`
- Purpose: Core FS backend interface header; defines shader visitor/generator classes, per-stage payload layouts, optimization pass entrypoints, and helper APIs shared across Intel ELK FS compilation.
- Important symbols/config: `elk_fs_visitor` (front-end/lowering/optimization/RA orchestration), `elk_fs_generator` (final codegen), `elk_*_thread_payload` structs (stage-specific hardware payload registers), analyses (`live_analysis`, `regpressure_analysis`, `performance_analysis`), `dispatch_width`/`api_subgroup_size`, `shader_stats`.
- Dependencies: Internal IR/types (`elk_ir_fs.h`, `elk_shader.h`), liveness/perf analysis headers, NIR (`nir.h`), backend CFG/instruction abstractions via forward declarations.
- Integration role: Central contract between most FS passes (`opt_*`, lowering, scheduling, register assignment) and code emission; nearly every FS optimization `.cpp` depends on this API surface.
- Risks: Very high coupling; stage-casted payload access relies on runtime `assert`; `register_pressure::validate()` is currently stubbed (`true`), so stale-analysis bugs may hide; incorrect `invalidate_analysis()` usage can create subtle miscompiles.
- Study notes: Trace one full pipeline (`run_fs` -> lowers/opts -> `allocate_registers` -> `elk_fs_generator::generate_code`) and map where each `opt_*` is expected pre/post-RA.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_fs_bank_conflicts.cpp`
- Purpose: Post-register-allocation GRF bank-conflict mitigation by permuting register “atoms” to reduce ternary instruction bank conflicts.
- Important symbols/config: `partitioning`, `shader_reg_partitioning`, `shader_reg_constraints`, `shader_conflict_weight_matrix`, `optimize_reg_permutation`, `bank_of`, `elk_fs_visitor::opt_bank_conflicts()`, `elk_has_bank_conflict()`.
- Dependencies: FS IR/CFG iteration, device info (`devinfo->ver`, `has_pln`), SIMD intrinsics (`__SSE2__` path) with scalar fallback.
- Integration role: Late pass after RA (`assert(grf_used)`), rewrites `inst->dst/src` physical mapping while preserving semantics; feeds final code quality, not correctness.
- Risks: Heuristic cost model (loop scale `*10`) and Gfx7-9 assumptions; explicit TODO for Gfx10+ rules; `int16_t` saturated weights can lose precision on very large shaders; conservative constraints may limit gains.
- Study notes: Compare generated code/perf with pass on/off for ternary-heavy shaders; validate conflict estimates vs hardware counters where available.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_fs_builder.h`
- Purpose: IR construction helper (`elk::fs_builder`) used to emit/insert FS instructions with consistent execution width, channel group, masking, and annotations.
- Important symbols/config: builder placement (`at`, `at_end`), execution controls (`group`, `quarter`, `exec_all`), typed `emit` overloads, ALU helper macros, `LOAD_PAYLOAD`, `emit_scan*`, fixups (`fix_math_operand`, `fix_3src_operand`, `fix_unsigned_negate`).
- Dependencies: FS instruction/register types, visitor allocator/mem_ctx, EU opcode/type utilities, device generation checks.
- Integration role: Used broadly by passes/lowerings to create legal hardware-compatible IR while hiding many per-op restrictions.
- Risks: Hidden temp-vgrf insertion in fixups can increase pressure; misuse of `group`/`force_writemask_all` can create invalid channel semantics; many generation-specific special-cases are easy to regress.
- Study notes: Audit call sites that rely on implicit fixups (math/3src) and confirm those temps are expected in register-pressure-sensitive paths.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_fs_cmod_propagation.cpp`
- Purpose: Removes/absorbs flag-setting compares by propagating conditional modifiers into producer instructions (e.g., `CMP x,0` -> producer `.cmod`).
- Important symbols/config: `cmod_propagate_cmp_to_add`, `cmod_propagate_not`, `opt_cmod_propagation_local`, `elk_fs_visitor::opt_cmod_propagation()`, extensive checks for flag hazards, saturation behavior, float/int corner cases.
- Dependencies: CFG reverse scans, instruction flag read/write metadata, device semantics, half-float helpers.
- Integration role: Mid-optimization cleanup pass reducing instruction count and flag traffic; updates CFG IPs and invalidates instruction analyses when changed.
- Risks: Correctness depends on nuanced PRM flag semantics (NaN/Inf/sat behavior); overly strict checks lose optimizations, overly loose checks miscompile; fragile around flag-subregister aliasing.
- Study notes: Build targeted tests for NaN/Inf, saturated ops, and mixed integer/floating comparisons to guard propagation legality.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_fs_combine_constants.cpp`
- Purpose: Post-loop immediate-combining/promotion pass; hoists selected constants into GRFs (`mov`) to satisfy opcode constraints and improve co-issue on Gen7.
- Important symbols/config: candidate model (`value`), greedy combiner (`combine_constants_greedy`), immediate table (`imm`), placement via IDOM intersection, slot allocator (`allocate_slots`/`parcel_out_registers`), profitability (`must_promote` or `uses_by_coissue >= 4`).
- Dependencies: CFG, idom analysis, builder insertion, device-gen quirks (HF alignment on Gen8, coissue only on Gen7), constant type/negation math.
- Integration role: Late optimization transforming many IMM operands into shared VGRF loads, then rewriting uses and fixing SEL typing/ordering.
- Risks: Complex sign/typing/negation logic is bug-prone; can increase register pressure; rare CFG rebuild path around nested `DO` placement indicates structural fragility.
- Study notes: Verify net wins with reg-pressure/perf stats; inspect shaders with many half-float constants and nested control flow.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_fs_copy_propagation.cpp`
- Purpose: Two-stage copy propagation: local intra-block propagation plus global dataflow-based propagation of available copies.
- Important symbols/config: `acp_entry` and RB-tree ACP tables (`by_dst`/`by_src`), `fs_copy_prop_dataflow` sets (`livein/liveout/copy/kill/undef/reachin/exec_mismatch`), `try_copy_propagate`, `try_constant_propagate`, `can_propagate_from`.
- Dependencies: Live-variable analysis, CFG graph traversal, register-region overlap math, many device-specific operand legality rules.
- Integration role: Major canonicalization pass enabling later DCE/CSE/RA quality by removing redundant moves and folding constants/copies into consumers.
- Risks: Very large legality surface (stride, type, send/EOT, alignment, source mods); exec-mask mismatch handling is subtle but critical for correctness across control flow.
- Study notes: Focus on invariant preservation when composing regions/strides; cross-check with backend validator failures and hardware restriction tables.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_fs_cse.cpp`
- Purpose: Local (per-basic-block) common subexpression elimination using an available-expression list.
- Important symbols/config: `is_expression`, `instructions_match`/`operands_match`, `aeb_entry`, `create_copy_instr`, `opt_cse_local`.
- Dependencies: Live-variable endpoints (to prune stale expressions), builder for temp copies, CFG block iteration, flag-read/write metadata.
- Integration role: Reduces duplicated computations before later passes; introduces temporaries when needed and replaces repeated expressions with copies.
- Risks: Local-only scope misses global redundancies; strict matching criteria can be brittle; must clear AEB at discard/halt boundaries to avoid mask-dependent misoptimization.
- Study notes: Inspect interactions with copy propagation and LOAD_PAYLOAD handling to avoid optimization ping-pong.

### FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_fs_dead_code_eliminate.cpp`
- Purpose: Backward dataflow-aware DCE removing dead writes/instructions based on block live-out and flag liveness.
- Important symbols/config: `can_eliminate`, `can_omit_write`, `dead_code_eliminate()`, null-dst rewrite then `NOP` removal, live/flag bitsets from `fs_live_variables`.
- Dependencies: Live variable analysis (`liveout`, `flag_liveout`), CFG reverse traversal, instruction side-effect/control-flow metadata.
- Integration role: Late cleanup pass shrinking IR and eliminating useless computation before/after other optimizations.
- Risks: Relies on precise liveness and partial-write modeling; conservative exclusions (`writes_accumulator`, side effects, control flow) protect correctness but may leave dead ops.
- Study notes: Pair with regression tests for predicated writes, flag consumers, and atomic/send opcodes where write omission is selectively allowed.

