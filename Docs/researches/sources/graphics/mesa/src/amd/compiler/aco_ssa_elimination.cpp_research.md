# Research: sources/graphics/mesa/src/amd/compiler/aco_ssa_elimination.cpp

Source group: `group-020720-e1ce90f031e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/amd/compiler/aco_scheduler_ilp.cpp`

- **Purpose:** Implements ACO’s local list scheduler for instruction-level parallelism (ILP) and VOPD pairing. It reorders within a 16-node sliding DAG to improve memory clause formation, hide latency, and increase ALU throughput.
- **Important symbols/configuration:** `SchedILPContext`, `InstrInfo`, `RegisterInfo`, `VOPDInfo`; `num_nodes=16`; `can_reorder()`, `get_vopd_info()`, `is_vopd_compatible()`, `select_instruction_ilp()`, `select_instruction_vopd()`, `create_vopd_instruction()`, `schedule_ilp()`, `schedule_vopd()`.
- **Dependencies:** Uses ACO IR (`Instruction`, `Program`, `Block`, opcodes/formats), cycle model via `get_cycle_info()`, clause logic via `should_form_clause()`, sync/semantics helpers (`get_sync_info`, `needs_exec_mask`), and bitset utilities.
- **Integration role:** Runs as a late scheduling stage over per-block instruction streams; `schedule_ilp()` handles general ILP scheduling, `schedule_vopd()` performs reverse traversal pairing for GFX11+ wave32.
- **Risks/edge cases:** Heuristic latencies (especially memory) can mispredict; strict/non-strict reorder rules around memory/volatile ops are subtle; VOPD compatibility is architecture-specific (GFX11.7/GFX12 behavior branches); dependency mask/transitive closure correctness is critical.
- **Study notes:** Focus on `add_entry/remove_entry` dataflow bookkeeping first, then candidate selection paths (ILP vs VOPD), then VOPD swap/operand-swizzle rules.

## FILE: `sources/graphics/mesa/src/amd/compiler/aco_shader_info.h`

- **Purpose:** Central ABI/key/config header for ACO shader compilation metadata (prolog/epilog keys, shader-stage info, compiler options, statistics enums, symbol ids, trap handler layout).
- **Important symbols/configuration:** `aco_vs_prolog_info`, `aco_ps_prolog_info`, `aco_ps_epilog_info`, `aco_shader_info`, `aco_compiler_options`, `aco_statistic`, `aco_symbol_id`, `aco_trap_handler_layout`, limits like `MAX_SGPRS`, `MAX_VGPRS`, `MAX_LDS_SIZE`.
- **Dependencies:** Includes AMD/common compiler headers (`ac_gpu_info.h`, `ac_shader_args.h`, `shader_enums.h`, etc.); consumed by multiple passes and backend codegen.
- **Integration role:** Defines interface contracts between front-end key creation, mid-end decisions, and backend emission/runtime ABI handling.
- **Risks/edge cases:** Layout/limit constants must track hardware ABI exactly; trap handler struct changes are high-risk for compatibility; boolean/bitfield-like options can drift across callers.
- **Study notes:** Treat as authoritative schema; cross-check where each sub-struct is populated and consumed before changing fields.

## FILE: `sources/graphics/mesa/src/amd/compiler/aco_spill.cpp`

- **Purpose:** Main SSA-form register spilling pass (Braun/Hack-inspired), including spill decision heuristics, rematerialization, CFG coupling code, spill-slot interference coloring, and lowering pseudo spill/reload to hardware ops.
- **Important symbols/configuration:** `spill_ctx`; `gather_ssa_use_info()`, `get_rematerialize_info()`, `init_live_in_vars()`, `add_coupling_code()`, `process_block()`, `spill_block()`, `assign_spill_slots()`, `spill_vgpr()/reload_vgpr()`, top-level `spill()`.
- **Dependencies:** ACO IR/builder/util; liveness (`live_var_analysis`), CSSA lowering (`lower_to_cssa`), register-demand helpers, architecture-specific scratch/LDS limits and opcode forms.
- **Integration role:** Core pressure-reduction pass when occupancy target is not met (`program->num_waves==0` path); updates program config (`spilled_{s,v}gprs`, scratch/LDS sizing) and rewrites IR.
- **Risks/edge cases:** Complex loop/phi handling and rename propagation can break SSA if incorrect; spill heuristics are approximate; call-preserved and nested-loop interactions are fragile; SGPR-via-linear-VGPR path and scratch overflow handling are architecture-sensitive.
- **Study notes:** Read in phases: (1) decision model (`ssa_infos`, scoring), (2) CFG coupling/phi handling, (3) slot assignment/interference, (4) hardware lowering paths (GFX9+ scratch vs pre-GFX9 mubuf, LDS hybrid).

## FILE: `sources/graphics/mesa/src/amd/compiler/aco_spill_preserved.cpp`

- **Purpose:** Spills/restores ABI-preserved registers around callee boundaries and calls, complementing general spilling with preserved-register correctness.
- **Important symbols/configuration:** `spill_preserved_ctx`, `postdom_info`; `init_block_info()`, `emit_preserved_spills()`, `emit_call_spills()`, `emit_spills_reloads()`, `emit_vgpr_spills_reloads()`, `emit_sgpr_spills_reloads()`, `spill_preserved()`.
- **Dependencies:** ACO IR/builder; callee ABI metadata (`preservedRegisters`, block size), CFG/postdom traversal, existing pseudo ops (`p_reload_preserved`, `p_return`, `p_start_linear_vgpr`).
- **Integration role:** Runs for `is_callee` and/or `has_call`; inserts targeted spill/reload sequences and updates scratch byte requirements.
- **Risks/edge cases:** Postdom-based reload placement must remain valid across loops/divergence; linear VGPR reload clobbers SCC so placement is constrained; choosing exec backup SGPR at entry/return is correctness-critical.
- **Study notes:** Track three classes separately (VGPR, linear VGPR, SGPR); understand why SGPR spills are lane-packed into linear VGPRs.

## FILE: `sources/graphics/mesa/src/amd/compiler/aco_ssa_elimination.cpp`

- **Purpose:** Eliminates phi nodes by collecting predecessor copies and inserting `p_parallelcopy` before block terminators.
- **Important symbols/configuration:** `phi_info`, `ssa_elimination_ctx`; `collect_phi_info()`, `insert_parallelcopies()`, public `ssa_elimination()`.
- **Dependencies:** ACO IR phi conventions (`p_phi`, `p_linear_phi`), predecessor edge sets (logical vs linear), pseudo scratch-reg flags on phi metadata.
- **Integration role:** Transitional lowering step from SSA-style phis to explicit copies suitable for later lowering/scheduling/RA stages.
- **Risks/edge cases:** Correct predecessor mapping (logical vs linear) is essential; must skip undefined/same-register operands; scratch SGPR requirements must propagate to generated parallelcopy.
- **Study notes:** Small but foundational pass; useful to review together with CSSA and parallelcopy lowering.

## FILE: `sources/graphics/mesa/src/amd/compiler/aco_statistics.cpp`

- **Purpose:** Computes compile-time statistics and rough performance estimates (latency/throughput/resource usage), plus code hash.
- **Important symbols/configuration:** `BlockCycleEstimator` with resource model, wait-counter tracking (`mem_ops`), dependency/resource scheduling methods; `get_perf_info()`, `get_wait_counter_info()`, `collect_presched_stats()`, `collect_preasm_stats()`, `collect_postasm_stats()`, `get_cycle_info()`.
- **Dependencies:** ACO IR opcode classes, wait-counter encoding (`wait_imm`), clause checks (`should_form_clause`), device/gfx-level properties.
- **Integration role:** Provides metrics used for diagnostics, perf reporting, and other passes (e.g., scheduler latency via `get_cycle_info()`).
- **Risks/edge cases:** Heuristic model intentionally approximate; architecture branching (GFX generations, dual-issue assumptions) can drift from hardware reality; block frequency estimation is simplistic.
- **Study notes:** Distinguish “for reporting” vs “for transformation inputs”; `get_cycle_info()` is shared utility while full estimator is for stats.

## FILE: `sources/graphics/mesa/src/amd/compiler/aco_util.h`

- **Purpose:** Shared utility primitives: custom span/small-vector types, monotonic allocator/resource, PMR-like container aliases, sparse bitset-based `IDSet`, and bitfield helper templates.
- **Important symbols/configuration:** `span<T>`, `monotonic_buffer_resource`, `monotonic_allocator<T>`, aliases `aco::map/unordered_map/unordered_set`, `IDSet`, `bitfield_uint`, `bitfield_array`, `small_vec<T,Size>`.
- **Dependencies:** Mesa util macros/math/bit ops; C++ STL containers/iterators/type traits.
- **Integration role:** Infrastructure layer used broadly across compiler passes (notably spill passes use monotonic containers and `IDSet` heavily).
- **Risks/edge cases:** Manual memory management and custom iterators require strict lifetime/alias discipline; many containers assume trivially destructible or no destructor paths; bitfield helpers rely on compile-time invariants.
- **Study notes:** If debugging pass memory/perf behavior, inspect monotonic allocator usage and `IDSet` iteration semantics first.

