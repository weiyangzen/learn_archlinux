# Research: sources/graphics/mesa/src/gallium/drivers/lima/ir/gp/reduce_scheduler.c

Source group: `group-021060-15ab0841aa8c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/graphics/mesa/src/gallium/drivers/lima/ir/gp/codegen.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/lima/ir/gp/codegen.c)
- **Purpose:** Final GP IR instruction encoding pass; maps scheduled `gpir_instr` slots into packed `gpir_codegen_instr` bitfields and emits shader binary/state metadata.
- **Important symbols/config:** `gpir_get_alu_input()`, per-slot encoders (`gpir_codegen_mul0_slot`, `add0_slot`, `complex_slot`, etc.), `gpir_codegen_prog()`, `gpir_codegen_acc_same_op()`.
- **Dependencies:** Uses IR structures from `gpir.h`, wire format enums/struct from `codegen.h`, shader container/debug flags from `lima_context.h`, allocator `rzalloc_array`.
- **Integration role:** Consumes scheduler output (`instr->slots`, block `instr_offset`) and produces `comp->prog->shader`, `shader_size`, prefetch index, branch targets; optionally disassembles for debug.
- **Risks:** Heavy reliance on invariants/asserts (latency diff `<3`, slot compatibility, branch target `<0x200`); magic field `unknown_1` values (`12` temp store, `13` branch); alias `p1_complex == ident` requires manual source swapping.
- **Study notes:** Track how op lowering choices constrain encodings (e.g., `complex1/select` dual-slot behavior, mov/neg encoded via identity source tricks).

## [sources/graphics/mesa/src/gallium/drivers/lima/ir/gp/codegen.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/lima/ir/gp/codegen.h)
- **Purpose:** Defines GP machine-facing enums and packed instruction layout.
- **Important symbols/config:** `gpir_codegen_src`, `gpir_codegen_load_off`, `gpir_codegen_store_src`, `gpir_codegen_*_op`, packed `gpir_codegen_instr`.
- **Dependencies:** Shared by codegen and disassembler; layout implicitly tied to hardware bit encoding.
- **Integration role:** ABI contract between compiler backend and runtime shader consumer/disassembler.
- **Risks:** Bitfield packing and enum numeric values are hardware-sensitive; source aliasing (`ident` and `p1_complex` both `22`) is non-obvious and easy to misuse.
- **Study notes:** Keep this header as canonical when validating disassembly or adding new op mappings.

## [sources/graphics/mesa/src/gallium/drivers/lima/ir/gp/disasm.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/lima/ir/gp/disasm.c)
- **Purpose:** Human-readable disassembly of packed GP instructions for debugging/validation.
- **Important symbols/config:** `print_src()`, `print_dest()`, `print_mul/acc/pass/complex()`, `gpir_disassemble_program()`, local `gp_unit` mapping.
- **Dependencies:** Uses encoded format from `codegen.h`; semantic assumptions from scheduler/codegen conventions.
- **Integration role:** Debug-side mirror of encoder semantics; used from `gpir_codegen_prog()` when GP debug is enabled.
- **Risks:** Must stay in sync with encoder quirks (source aliasing, select/complex operand reorder, branch target high-bit logic, temporary address ops).
- **Study notes:** Useful oracle for understanding pipeline timing references (`^N` virtual produced-value indexing across instructions).

## [sources/graphics/mesa/src/gallium/drivers/lima/ir/gp/gpir.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/lima/ir/gp/gpir.h)
- **Purpose:** Core GP IR data model and pass interface declarations.
- **Important symbols/config:** `gpir_op`, `gpir_op_info`, `gpir_node` (+ `sched/rsched/vreg/preg` unions), `gpir_instr` slot/state accounting, dependency kinds (`INPUT/OFFSET/RAW/WAR`), pass entrypoints (`optimize`, `lower`, `regalloc`, `schedule`, `codegen`).
- **Dependencies:** Mesa list/bitset/math utilities, Lima IR types.
- **Integration role:** Shared contract across all GP backend stages; scheduler invariants for move reservation are documented here.
- **Risks:** Many passes mutate shared union fields and assume phase ordering; violating documented ALU slot invariants can break scheduling correctness.
- **Study notes:** Read the `gpir_instr` invariant comment block carefully before touching scheduler/instr placement logic.

## [sources/graphics/mesa/src/gallium/drivers/lima/ir/gp/instr.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/lima/ir/gp/instr.c)
- **Purpose:** Instruction container creation and legality checks for placing/removing nodes in hardware slots.
- **Important symbols/config:** `gpir_instr_create()`, `gpir_instr_try_insert_node()`, per-domain checks (`insert_alu/reg0/reg1/mem/store`), spill-move helper (`gpir_instr_spill_move()`), invariant deltas (`slot_difference`, `non_cplx_slot_difference`).
- **Dependencies:** `gpir_op_infos` slot preferences and `gpir_codegen_acc_same_op()` to enforce shared ACC opcode.
- **Integration role:** Low-level feasibility engine used by scheduler speculative placement and rollback.
- **Risks:** Subtle accounting between max/next-max/store reservations; dual-slot ops (`complex1/select`) and move spilling can desync if remove path misses mirrored updates.
- **Study notes:** This file is the “policy gate” for whether a candidate schedule step is legal.

## [sources/graphics/mesa/src/gallium/drivers/lima/ir/gp/lower.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/lima/ir/gp/lower.c)
- **Purpose:** Pre-scheduler lowering from higher-level/unsupported ops into GP-executable node patterns.
- **Important symbols/config:** `gpir_pre_rsched_lower_prog()`, lowering helpers for `neg`, `complex` ops (`rcp/rsqrt/exp2/log2` decomposition), `eq/ne`, `abs`, `not`, unconditional branch, const/load duplication, dummy nodes for two-slot consumers.
- **Dependencies:** Uses op metadata (`dest_neg`, `src_neg`, `may_consume_two_slots`) and graph rewrite utilities from `node.c`.
- **Integration role:** Normalizes IR into forms expected by RA/scheduler/codegen, especially latency-constrained complex sequences and move-friendly structures.
- **Risks:** Graph rewrites are dependency-sensitive; incorrect dep replacement can create cycles or stale child pointers; constant lowering affects uniform indexing/state size.
- **Study notes:** Complex op lowering pipeline (`preexp2`/`impl`/`complex2`/`complex1`/`postlog2`) is key to later scheduling constraints.

## [sources/graphics/mesa/src/gallium/drivers/lima/ir/gp/nir.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/lima/ir/gp/nir.c)
- **Purpose:** Front-end translation from NIR vertex shader IR into GP IR graph plus backend pipeline orchestration.
- **Important symbols/config:** `gpir_emit_function()`, `gpir_emit_alu/intrinsic/load_const`, `nir_to_gpir_opcodes`, SSA/register tracking (`node_for_ssa`, `reg_for_ssa`, `vector_ssa`), `gpir_compile_nir()`.
- **Dependencies:** NIR APIs, Lima shader state struct, downstream GP passes.
- **Integration role:** Entry point that builds blocks/nodes/branches, runs optimize→lower→schedulers→regalloc→codegen, then fills output/varying metadata for runtime.
- **Risks:** Limited intrinsic/op support (no texture, no undef, no indirect uniform indexing); correctness depends on cross-block register store/load insertion logic.
- **Study notes:** `register_node_ssa()` cross-block use detection drives explicit register materialization and later RA pressure.

## [sources/graphics/mesa/src/gallium/drivers/lima/ir/gp/node.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/lima/ir/gp/node.c)
- **Purpose:** Node/dependency graph primitives and opcode capability table.
- **Important symbols/config:** `gpir_op_infos[]` (slot options, negation support, type, spill/schedule flags), `gpir_node_create`, dep add/remove/replace helpers, debug printers.
- **Dependencies:** Central for all passes; alloc/list utilities.
- **Integration role:** Encodes hardware capability model used by schedulers and lowerers; provides safe graph mutation APIs.
- **Risks:** `gpir_node_replace_succ()` only rewrites `GPIR_DEP_INPUT`; non-input deps require separate handling; op metadata correctness is foundational.
- **Study notes:** When adding ops, update both `gpir_op` enum and `gpir_op_infos` slot/type traits consistently.

## [sources/graphics/mesa/src/gallium/drivers/lima/ir/gp/optimize.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/lima/ir/gp/optimize.c)
- **Purpose:** Early control-flow and boolean simplifications plus DCE not covered elsewhere.
- **Important symbols/config:** `optimize_branches()`, `optimize_not()`, `dead_code_eliminate()`, `gpir_optimize()`.
- **Dependencies:** Operates on block order/successor links and node graph rewrites.
- **Integration role:** Reduces unnecessary nodes/branches before lowering and scheduling, improving pressure and instruction count.
- **Risks:** Branch optimization assumes specific block layout pattern; incorrect successor updates can break CFG consistency; DCE of reg stores relies on conservative read scan.
- **Study notes:** This pass intentionally targets NIR lowering artifacts (conditional continue/break and redundant not chains).

## [sources/graphics/mesa/src/gallium/drivers/lima/ir/gp/reduce_scheduler.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/lima/ir/gp/reduce_scheduler.c)
- **Purpose:** Pre-RA reorder pass using register-pressure-sensitive scheduling heuristic.
- **Important symbols/config:** `schedule_calc_sched_info()`, ready-list ordering by parent index/reg pressure/EST, `add_false_dependencies()` for WAR constraints, `gpir_reduce_reg_pressure_schedule_prog()`.
- **Dependencies:** Uses graph deps and op flags (`schedule_first`).
- **Integration role:** Reorders nodes per block to reduce live pressure before global register allocation.
- **Risks:** Heuristic quality-sensitive; adding false deps changes feasible order and must align with later scheduler assumptions.
- **Study notes:** Distinct from final hardware scheduler; this is structural ordering for RA friendliness.

## [sources/graphics/mesa/src/gallium/drivers/lima/ir/gp/regalloc.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/lima/ir/gp/regalloc.c)
- **Purpose:** Two-layer allocation: graph-coloring for cross-block regs, then value-register/fake-dependency assignment for scheduler safety.
- **Important symbols/config:** Liveness (`calc_liveness`), interference graph (`add_interference`), simplify/select coloring (`do_regalloc`), physical assignment (`assign_regs`), value-reg allocator (`regalloc_value_regs`) with fake WAR deps.
- **Dependencies:** Bitset/dynarray utilities, block successor CFG, scheduler conventions (`value_reg`, fake deps).
- **Integration role:** Produces physical reg indices/components for load/store_reg nodes and constraints ensuring post-RA scheduler avoids impossible live-set states.
- **Risks:** No spill fallback in graph coloring (hard failure); correctness of fake deps is critical to avoid scheduler deadlock/spill explosions.
- **Study notes:** `PHYSREG_LIVE` sentinel and live-range splitting-by-eviction are central to blending physical and value register spaces.

## [sources/graphics/mesa/src/gallium/drivers/lima/ir/gp/scheduler.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/lima/ir/gp/scheduler.c)
- **Purpose:** Final bottom-up hardware scheduler for GP pipeline with latency windows, bypass-network threading, move insertion, and on-the-fly spilling to regs.
- **Important symbols/config:** Distance constraints (`gpir_get_min_dist/max_dist`), ready-list mechanics, speculative placement (`schedule_try_node` + undo), max/next-max reservation logic, spill pipeline (`try_spill_node`, load insertion), move generation (`create_move`, `place_move`), per-instr loop (`schedule_one_instr`).
- **Dependencies:** Tight coupling with `instr.c` invariants, op slot metadata, RA-produced fake deps/value regs, and complex-op lowering shapes.
- **Integration role:** Converts dependency graph into ordered `gpir_instr` slot assignments that codegen can encode directly.
- **Risks:** Extremely invariant-heavy; subtle bugs can cause unschedulable states or infinite move/spill churn; complex1/postlog2 special handling is fragile but necessary.
- **Study notes:** The large header comment is essential design documentation; keep it aligned with implementation when changing scheduling policy.

