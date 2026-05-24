# Research: sources/graphics/mesa/src/gallium/drivers/lima/ir/pp/node_to_instr.c

Source group: `group-021061-8266629cb30e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/lima/ir/pp/codegen.c`
- **Purpose:** Final PPIR instruction encoder; packs scheduled/regallocated `ppir_instr` into Utgard PP binary words (`comp->prog->shader`).
- **Important symbols/config:** `ppir_codegen_encode_*` per slot, `ppir_codegen_encode_slot[]`, `ppir_codegen_field_size[]`, `get_instr_encode_size()`, `encode_instr()`, `ppir_codegen_prog()`, `PPIR_INSTR_SLOT_*` ordering contract.
- **Dependencies:** `ppir.h` IR structures/slots, `codegen.h` packed field layouts, Mesa helpers (`_mesa_float_to_half`, `ffs`, list iteration), `lima_debug`.
- **Integration role:** Consumes instruction stream after lowering/scheduling/regalloc/compact; computes `instr->offset`/`encode_size`, writes control word (`count/fields/sync/stop/prefetch`) and payload bits, sets final shader byte size.
- **Risks:** Heavy reliance on bitfield layout and magic values (`unknown_*`, `0x39001`, discard words); fragile to ABI/compiler bitfield behavior and hardware reverse-engineering mismatches; branch target math depends on correct `offset`/`encode_size`.
- **Study notes:** Compare with `disasm.c` for round-trip validation; derivative/texture force `sync`; pipeline-register assumptions (`^vmul/^fmul/^uniform`) are central for correctness.

### `sources/graphics/mesa/src/gallium/drivers/lima/ir/pp/codegen.h`
- **Purpose:** Canonical binary encoding schema for PP instructions/control/data fields.
- **Important symbols/config:** `ppir_codegen_ctrl`, `ppir_codegen_field_shift`, packed structs/unions for varying/sampler/uniform/vector/scalar/combine/temp/branch, opcode enums, special discard constants.
- **Dependencies:** C bitfields + `__packed__`; shared with encoder (`codegen.c`) and decoder (`disasm.c`).
- **Integration role:** Defines the binary contract across codegen/disassembly/debugging; slot bit indices must match field extraction order.
- **Risks:** Bitfield portability/endian/compiler-layout sensitivity; many `unknown_*` reserved bits imply reverse-engineered semantics and potential latent incompatibilities.
- **Study notes:** Treat this as ISA map for Lima PP backend; when changing ops/fields, update both encode and disassemble paths in lockstep.

### `sources/graphics/mesa/src/gallium/drivers/lima/ir/pp/compact.c`
- **Purpose:** Post-regalloc compaction pass to merge trivial combiner-only instructions into previous instructions.
- **Important symbols/config:** `instr_has_single_slot()`, `ppir_compact_prog()`, checks `PPIR_INSTR_SLOT_ALU_COMBINE`.
- **Dependencies:** `ppir_instr` slot model and block instruction list manipulation.
- **Integration role:** Runs late (after regalloc) to reduce instruction count without re-running full scheduling.
- **Risks:** Reverse walk logic has an early `break` once a single-slot combiner is found, which can limit compaction opportunities in a block; list deletion must preserve dependency correctness.
- **Study notes:** Validate with instruction dumps before/after compacting; this pass assumes dependencies are no longer used afterward (as noted in `nir.c` pipeline).

### `sources/graphics/mesa/src/gallium/drivers/lima/ir/pp/disasm.c`
- **Purpose:** Human-readable disassembler for encoded PP instructions.
- **Important symbols/config:** `print_*` family per field type, opcode-name tables (`vec4_mul_ops`, `float_acc_ops`, etc.), `ppir_disassemble_instr()`, local `bitcopy()`.
- **Dependencies:** `codegen.h` field definitions, half-float conversion, output `FILE*`.
- **Integration role:** Debug/verification tool used by codegen debug print path; mirrors field sizes/order for decode.
- **Risks:** Decode must stay synchronized with encoder field sizes and semantics; special-case combine interpretation (`mul.s2`, `atan_pt2`) is easy to regress.
- **Study notes:** Useful oracle for investigating backend bugs; check printed condition decoding and target offset handling for branches.

### `sources/graphics/mesa/src/gallium/drivers/lima/ir/pp/instr.c`
- **Purpose:** Instruction object lifecycle and node-to-slot insertion rules/constraints.
- **Important symbols/config:** `ppir_instr_create`, `ppir_instr_add_dep`, `ppir_instr_insert_mul_node`, `ppir_instr_insert_node`, constant packing via `ppir_instr_insert_const`, debug printers.
- **Dependencies:** `ppir_op_infos[]` slot capabilities, node dependency graph APIs, pipeline register semantics.
- **Integration role:** Core legality gate for packing nodes into instruction slots; enforces hardware hazards (branch vs combiner, select/fmul constraints, pipeline destination rules).
- **Risks:** Many intertwined scheduling guards are fragile; subtle slot checks can silently block valid merges or allow bad ones. One condition appears suspicious: in add-slot pipelined-predecessor check, scalar path uses `PPIR_INSTR_SLOT_ALU_SCL_ADD` where a mul-slot reference is likely intended.
- **Study notes:** This file is key for understanding why specific fusion opportunities happen/fail; trace with `ppir_instr_print_list()` and dep printouts.

### `sources/graphics/mesa/src/gallium/drivers/lima/ir/pp/liveness.c`
- **Purpose:** Backward dataflow liveness analysis per instruction for regalloc interference construction.
- **Important symbols/config:** `ppir_liveness_compute_live_sets()`, `ppir_liveness_instr_srcs()`, `ppir_liveness_instr_dest()`, `live_set`, `live_mask` (component tracking), `live_internal`.
- **Dependencies:** `BITSET_*` utilities, register masks for non-SSA values, CFG successor links.
- **Integration role:** Computes convergence fixed-point across blocks; feeds regalloc graph edges and internal conflicts.
- **Risks:** Correctness depends on accurate successor CFG and mask math; component-mask handling for non-SSA regs is subtle and can mis-handle partial writes if broken.
- **Study notes:** Strong comments provide algorithm rationale; verify corner cases: same-instr read/write, multi-destination interference, empty-block successor skipping.

### `sources/graphics/mesa/src/gallium/drivers/lima/ir/pp/lower.c`
- **Purpose:** Legalization/lowering from generic PPIR nodes into hardware-friendly forms and pipeline-usable patterns.
- **Important symbols/config:** `ppir_lower_funcs[]` dispatch; key transforms for `const/load/texture/select/branch/ddx/ddy/modifier folds/accum arg swap`.
- **Dependencies:** Node graph rewrite helpers (`ppir_node_insert_mov`, dep replacement), slot schedulability checks, pipeline regs (`^const/^uniform/^sampler/^fmul`).
- **Integration role:** Prepares IR before global optimization and node-to-instr packing; crucial for enabling instruction fusion and avoiding illegal forms.
- **Risks:** Graph rewrites across preds/succs are error-prone; branch-condition merge logic must preserve semantics; select-condition pipeline fallback is delicate.
- **Study notes:** This is the semantic-shaping pass; inspect when unexpected extra `mov` appears or when branch/select codegen differs from NIR intent.

### `sources/graphics/mesa/src/gallium/drivers/lima/ir/pp/nir.c`
- **Purpose:** Frontend lowering from NIR CFG/instructions to PPIR graph + compile pipeline orchestration.
- **Important symbols/config:** emitters (`ppir_emit_alu/intrinsic/tex/jump/...`), NIR opcode map `nir_to_ppir_opcodes`, block map hash table, `ppir_compile_nir()` pass sequence.
- **Dependencies:** NIR APIs, Mesa hash/list/ralloc utilities, backend passes (`lower/opt/node_to_instr/schedule/regalloc/compact/codegen`).
- **Integration role:** Entry point for fragment shader PP backend; builds blocks, edges, nodes, dependencies, output mapping, then runs full backend pipeline.
- **Risks:** Unsupported NIR ops/intrinsics hard-fail; complex control-flow emission (`if`/loop/discard blocks) can mis-handle targets if assumptions break.
- **Study notes:** `ppir_compile_nir()` is the best high-level roadmap; texture path has special `load_coords` promotion and perspective handling worth tracing.

### `sources/graphics/mesa/src/gallium/drivers/lima/ir/pp/node.c`
- **Purpose:** Node/dependency graph core implementation plus op metadata table (`ppir_op_infos`).
- **Important symbols/config:** `ppir_op_infos[]` slot/type capabilities, `ppir_node_create`, dep add/remove/replace helpers, cross-block mov insertion, debug tree printer.
- **Dependencies:** `ppir.h` type system, list/ralloc helpers, naming/indexing via `var_nodes`.
- **Integration role:** Foundational IR manipulation used by all passes; defines legal slot options that drive scheduling/insertion behavior.
- **Risks:** Dependency rewiring and cross-block source retargeting are fragile; wrong `ppir_op_infos` slot metadata can destabilize multiple downstream passes.
- **Study notes:** Keep `ppir_op_infos` synchronized with lowering/codegen support; inspect `ppir_node_insert_mov()` when debugging cross-block use rewrites.

### `sources/graphics/mesa/src/gallium/drivers/lima/ir/pp/node_to_instr.c`
- **Purpose:** Converts dependency graph nodes into packed multi-slot instruction objects.
- **Important symbols/config:** `ppir_do_node_to_instr_try_insert`, `ppir_do_one_node_to_instr`, ready-list scheduling heuristic (`ppir_node_score`), dependency build `ppir_build_instr_dependency`.
- **Dependencies:** Slot insertion rules from `instr.c`, node graph topology, pipeline destination semantics.
- **Integration role:** Bridge between graph IR and instruction-level scheduler/regalloc; determines instruction granularity and many fusion outcomes.
- **Risks:** Heuristic ordering impacts register pressure and code quality; fallback mov creation for const/load pipeline limitations can cascade into extra pressure.
- **Study notes:** If final code is unexpectedly long, inspect this pass first; root-by-root backward expansion logic strongly shapes fusion opportunities.

### `sources/graphics/mesa/src/gallium/drivers/lima/ir/pp/opt.c`
- **Purpose:** PPIR optimization passes on blocks/branches and dead code.
- **Important symbols/config:** `ppir_remove_empty_blocks`, `ppir_opt_store_output`, `ppir_opt_cond_branch`, `ppir_opt_propagate_branch_target`, `ppir_dce`, top-level `ppir_opt_prog()` loops.
- **Dependencies:** Block successor graph, branch-node mutation helpers, node successor scan.
- **Integration role:** Simplifies CFG and removes redundant moves/branches before node-to-instr and regalloc.
- **Risks:** CFG rewrites/inverted conditions are correctness-sensitive; DCE scans explicit uses manually and includes complex register-component logic. One loop in register-use scan appears suspect (`for (int j = 0; j < src->reg->num_components; i++)`) and may be a bug.
- **Study notes:** Re-run debug dumps after each opt stage when diagnosing branch miscompiles or unexpected unreachable blocks.

### `sources/graphics/mesa/src/gallium/drivers/lima/ir/pp/ppir.h`
- **Purpose:** Central PPIR IR/type/API definition header.
- **Important symbols/config:** op enum (`ppir_op_*`), node/instr/block/compiler structs, slot enum, target/pipeline/output enums, inline helpers for src/dest/register mapping and masks.
- **Dependencies:** Mesa utility headers (`list`, `set`, math), Lima IR/output enums.
- **Integration role:** Shared contract for all PPIR passes and codegen/disasm; helper inlines encode many invariants (e.g., pipeline reg index mapping to vec4 register space).
- **Risks:** Any layout/helper change ripples everywhere; inline assumptions (e.g., pipeline index arithmetic, scalar detection via mask patterns) must match hardware and pass expectations.
- **Study notes:** Start here to understand data model and invariants; especially `ppir_node_target_assign`, `ppir_target_get_*_reg_index`, and slot enums.

### `sources/graphics/mesa/src/gallium/drivers/lima/ir/pp/regalloc.c`
- **Purpose:** Register allocation for PPIR with spilling support.
- **Important symbols/config:** `PPIR_REG_COUNT (6*4)`, RA classes (vec/head-vec), liveness reset/build, interference graph solve, spill heuristics, spill rewrite helpers (`load_temp`/`store_temp` insertion).
- **Dependencies:** Mesa `register_allocate` library, liveness pass, instruction slots (uniform/store availability), shader state stack size/output regs.
- **Integration role:** Assigns physical scalar channels, handles spills/fills, sets final output register indices in compiled shader state.
- **Risks:** Spill rewriting modifies both node graph and instructions and is complex; slot contention fallback creates extra mov/instr and can snowball pressure. Correctness depends on rerunning liveness/RA until fixed point.
- **Study notes:** Spill cost tuning (`slot_scale`) and `is_head` constraints are key performance levers; debug forcing via `lima_ppir_force_spilling` is useful for testing.

### `sources/graphics/mesa/src/gallium/drivers/lima/ir/pp/scheduler.c`
- **Purpose:** Instruction scheduling using a register-sensitive heuristic.
- **Important symbols/config:** `ppir_schedule_calc_sched_info` (EST + reg pressure), ordered ready list insertion (`parent_index`, pressure, EST), recursive schedule emission.
- **Dependencies:** Instruction dependency graph (`pred/succ` edges) built in node-to-instr stage.
- **Integration role:** Orders instructions inside each block prior to regalloc, directly affecting pressure and code quality.
- **Risks:** Heuristic tie-breaking may be suboptimal for certain DAG shapes; recursive scheduling assumes acyclic per-block instruction dependency graph.
- **Study notes:** Comments cite the scheduling paper and map implementation steps; inspect `reg_pressure` and `seq` when analyzing spill regressions.

