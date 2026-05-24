# Research: sources/graphics/mesa/src/amd/compiler/aco_live_var_analysis.cpp

Source group: `group-020714-aca8a2ce1090`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/compiler/aco_ir.h`

- **Purpose**: Master IR contract for ACO. Defines register/value abstractions, instruction formats, CFG/program containers, synchronization semantics, and pass entry points.
- **Important symbols/config**:
  - Debug flags (`DEBUG_VALIDATE_IR`, `DEBUG_NO_OPT`, etc.).
  - Memory model types (`storage_class`, `memory_semantics`, `sync_scope`, `memory_sync_info`).
  - FP behavior (`float_mode`, rounding/denorm enums).
  - Register/value core (`RegClass`, `Temp`, `PhysReg`, `Operand`, `Definition`, `RegisterDemand`).
  - Instruction hierarchy (`Instruction` + format-specific structs like `SMEM_instruction`, `MIMG_instruction`, `Pseudo_call_instruction`).
  - CFG/program state (`Block`, `Program`, `Stage`, `DeviceInfo`, `CompilationProgress`).
  - ABI modeling (`ABI`, raytracing ABI constants).
  - Compiler pipeline declarations (`lower_phis`, `live_var_analysis`, `register_allocation`, `lower_branches`, etc.).
- **Dependencies**: ACO opcode/info headers, AMD hardware/stage/shader util headers, Mesa util bitset/compiler helpers, STL containers.
- **Integration role**: Shared schema every pass reads/writes; most `.cpp` passes depend on these invariants and bitfield layouts.
- **Risks**:
  - Heavy bitfield/packing assumptions (`static_assert(sizeof(...))`) can break with layout/compiler changes.
  - Constant encoding paths in `Operand` are subtle (inline vs literal, 16/32/64-bit cases).
  - Kill/lateKill/copyKill flags directly influence RA correctness.
  - `is_dead()` depends on sync semantics; mis-tagged memory ops can cause wrong-code.
- **Study notes**: Start from `Temp`/`Operand`/`Definition`, then `Instruction` format dispatch helpers, then `Block`/`Program` and pass function list to understand full pipeline flow.

## `sources/graphics/mesa/src/amd/compiler/aco_live_var_analysis.cpp`

- **Purpose**: Backward liveness + register pressure analysis; annotates kill/lateKill/clobber info and computes occupancy-related demand (`num_waves`, limits).
- **Important symbols/config**:
  - Demand helpers: `get_live_changes()`, `get_temp_registers()`, `get_temp_reg_changes()`.
  - Core pass internals: `compute_live_out()`, `process_live_temps_per_block()`.
  - Occupancy math: `get_extra_sgprs()`, `get_sgpr_alloc()`, `get_vgpr_alloc()`, `get_addr_regs_from_waves()`, `max_suitable_waves()`, `update_vgpr_sgpr_demand()`.
  - Entry point: `live_var_analysis()`.
- **Dependencies**: `aco_ir.h`, `ac_shader_util.h`, CFG predecessor/successor shape, live-in sets, opcode class data (`instr_info`), tied-def query.
- **Integration role**: Produces metadata used by RA/scheduling/spilling; also sets program flags like `needs_vcc`, `fixed_reg_demand`, `max_call_spills`.
- **Risks**:
  - Correctness is sensitive to block ordering assumptions and pred/succ indexing for phi operands.
  - Late-kill heuristics for vectors/tied defs are complex and RA-critical.
  - Call-preservation accounting is nontrivial and easy to regress.
  - Occupancy formulas mix hardware limits, LDS, workgroup sizing, and ABI behavior.
- **Study notes**: Trace one block backward through DEF/KILL/GEN phases, then inspect how final `max_reg_demand` feeds `update_vgpr_sgpr_demand()`.

## `sources/graphics/mesa/src/amd/compiler/aco_lower_branches.cpp`

- **Purpose**: Lowers pseudo-branches to hardware SOPP branches and performs CFG/control-flow cleanup peepholes.
- **Important symbols/config**:
  - CFG mutation: `remove_linear_successor()`, `try_remove_simple_block()`, `try_stitch_linear_block()`, `try_rotate_latch_block()`.
  - Branch lowering: `can_remove_branch()`, `lower_branch_instruction()`.
  - Exec-mask cleanup: `eliminate_useless_exec_writes_in_block()`.
  - Loop optimization: `try_merge_break_with_continue()`.
  - Entry point: `lower_branches()`.
- **Dependencies**: `aco_builder.h`, `aco_ir.h`, opcode classes, `needs_exec_mask()`, block kind flags.
- **Integration role**: Bridges high-level branch pseudos into concrete branch ISA and trims redundant control-flow/exec writes before final codegen stages.
- **Risks**:
  - Aggressive CFG rewrites require exact pred/succ consistency; mistakes can orphan blocks.
  - Branch-removal heuristic depends on target path instruction mix and loop depth.
  - Exec write elimination must preserve later branch/condition correctness.
- **Study notes**: Compare input/output patterns around `p_cbranch_*`, then review safety gates in `can_remove_branch()`.

## `sources/graphics/mesa/src/amd/compiler/aco_lower_phis.cpp`

- **Purpose**: Lowers logical/divergent phi forms (`p_phi`, `p_boolean_phi`) into linearized forms plus explicit merge arithmetic/copies.
- **Important symbols/config**:
  - State tracking: `pred_defined`, `ssa_state`.
  - Output synthesis: `get_output()`, `init_outputs()`, `init_state()`.
  - Merge lowering: `build_merge_code()`, `build_const_else_merge_code()`, `build_empty_else_merge_code()`.
  - Phi transforms: `lower_phi_to_linear()`, `lower_subdword_phis()`.
  - Entry point: `lower_phis()`.
- **Dependencies**: Builder insertion around `p_logical_end`, block kind/depth metadata, logical vs linear preds.
- **Integration role**: Prepares phi structure for later CSSA/RA by removing divergent/logical complexities and normalizing operands.
- **Risks**:
  - Loop-header/loop-exit handling is delicate (back-edges, loop-carried boolean merges).
  - Specialized shortcuts assume constant masks are only `0`/`-1`.
  - Insertion-point correctness around logical-end and branch boundaries is critical.
- **Study notes**: Follow one `p_boolean_phi` at a merge block and track how per-pred outputs become a `p_linear_phi`.

## `sources/graphics/mesa/src/amd/compiler/aco_lower_subdword.cpp`

- **Purpose**: Eliminates/normalizes sub-dword temps and pseudo-vector ops into dword-safe operations with explicit packing/unpacking.
- **Important symbols/config**:
  - Conversion helpers: `dword_temp()`, `dword_def()`, `dword_op()`.
  - Packing model: `op_info`, `emit_pack()`.
  - Pseudo lowering: `emit_split_vector()`, `emit_create_vector()`, `process_block()`.
  - Entry point: `lower_subdword()`.
- **Dependencies**: Builder ops (`v_alignbyte`, shifts, split/create/extract pseudos), temp reg class table updates.
- **Integration role**: Canonicalizes representations so downstream passes can assume dword-oriented register behavior.
- **Risks**:
  - Byte-offset arithmetic and operand splitting are intricate.
  - Undef/constant folding during pack can silently change behavior if offsets are mishandled.
  - Extra moves/packing can increase pressure and affect scheduling.
- **Study notes**: Step through `emit_pack()` for multi-dword defs and mixed constant/temp inputs; this is the core algorithm.

## `sources/graphics/mesa/src/amd/compiler/aco_lower_to_cssa.cpp`

- **Purpose**: Converts IR to CSSA (per Boissinot et al.), building/coalescing phi-related parallel copies before RA.
- **Important symbols/config**:
  - Core data: `merge_set`, `copy`, `merge_node`, `cssa_ctx`.
  - Collection: `collect_parallelcopies()`.
  - Interference/coalescing: `defined_after()`, `dominates()`, `intersects()`, `interference()`, `try_merge_merge_set()`, `try_coalesce_copy()`.
  - Copy scheduling: `ltg_node`, `emit_copies_block()`, `emit_parallelcopies()`.
  - Entry point: `lower_to_cssa()`.
- **Dependencies**: Live-in data, dominance info, phi placement conventions, builder copy emission, register-demand recomputation.
- **Integration role**: Separates phi resolution/coalescing from RA; inserts ordered copies (or `p_parallelcopy`) while preserving spill correctness constraints.
- **Risks**:
  - Relies on accurate liveness/dominance; stale analyses can invalidate interference tests.
  - Coalescing + rename map must stay consistent across blocks and phi users.
  - Cyclic dependencies fallback to parallelcopy; pressure implications remain.
- **Study notes**: Map code to paper concepts: phi resources, merge sets, location-transfer graph; then trace one phi from collection to emitted copies and operand renames.

