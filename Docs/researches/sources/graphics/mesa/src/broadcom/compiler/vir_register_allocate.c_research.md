# Research: sources/graphics/mesa/src/broadcom/compiler/vir_register_allocate.c

Source group: `group-020819-14163c5ac3ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/broadcom/compiler/vir_register_allocate.c`

**Purpose**
- Implements V3D register allocation for VIR temporaries, including class constraints (physical RF vs accumulators), interference graph construction, custom register selection heuristics, and spill/fill insertion.
- Handles architecture differences (`has_accumulators`, V3D 4.2 vs 7.x) and shader-stage/threading constraints.

**Important Symbols / Configuration**
- Constants: `ACC_COUNT=6`, `IMPLICIT_RF_COUNT=1`, `PHYS_COUNT=64`.
- Class bits: `CLASS_BITS_PHYS`, `CLASS_BITS_ACC`, `CLASS_BITS_R5`; helpers `get_class_bit_any()`, `filter_class_bits()`, `choose_reg_class()`.
- Node/temp mapping: `temp_to_node()`, `node_to_temp()`.
- RA init: `vir_init_reg_sets()` builds per-thread register classes and populates legal reg sets.
- Main pass: `v3d_register_allocate()` builds graph, applies per-instruction constraints, adds interferences, runs `ra_allocate()`, and falls back to spilling.
- Spill logic:
  - Spill type classification: `SPILL_TYPE_UNIFORM`, `SPILL_TYPE_RECONSTRUCT`, `SPILL_TYPE_TMU`.
  - Selection: `v3d_choose_spill_node()` cost model penalizes TMU-sensitive and hazard regions.
  - Injection: `v3d_spill_reg()`, `v3d_emit_spill_tmua()`, `v3d_emit_tmu_spill()`.
  - Scratch base setup: `v3d_setup_spill_base()`.
- Reg choice callback path: `v3d_ra_select_callback()` with helpers `v3d_ra_favor_accum()`, `v3d_ra_select_accum()`, `v3d_ra_select_rf()`.

**Dependencies**
- Mesa RA utilities: `util/register_allocate.h` (`ra_*` APIs).
- Compiler IR/state: `v3d_compiler.h` (`v3d_compile`, `qinst`, liveness arrays, uniform APIs).
- Device capability branching: `common/v3d_device_info.h`.
- Uses many VIR helpers (`vir_*`) for IR edits and analysis.

**Integration Role**
- Produces `struct qpu_reg *temp_registers` mapping temp indices to assigned HW registers/magic accumulators.
- This mapping is consumed by lowering/encoding in `vir_to_qpu.c`.
- Also mutates VIR by inserting spill/fill code and recomputing liveness/interference, so later scheduling/packing sees final legal instruction stream.

**Risks / Fragile Areas**
- Spill insertion is correctness-critical around TMU sequences, `thrsw`, `ldvary`, implicit RF writes, and predication; bugs can silently corrupt values.
- Many architecture/stage-specific conditionals (V3D 4.2 vs 7.x, fragment vs compute) can regress if extended without full coverage.
- Heuristic thresholds (`available_rf_threshold`, `priority_threshold`, TMU spill scales) are performance-sensitive and may trade off compile success vs runtime quality.
- Heavy reliance on accurate liveness/IP recomputation after edits; stale intervals would break graph correctness.

**Study Notes**
- Read flow in order: `vir_init_reg_sets()` -> `v3d_register_allocate()` -> callback selection helpers -> spill path.
- Track invariants: accumulator invalid across `thrsw`, R5 restrictions for `ldunif`, rf0 hazards for implicit writes.
- Pay attention to `payload_conflict` / `is_program_end` flags: they encode hardware encoding/scheduling edge constraints not obvious from generic RA.

---

## `sources/graphics/mesa/src/broadcom/compiler/vir_to_qpu.c`

**Purpose**
- Lowers allocated VIR instructions (`qinst`) to concrete QPU encoding fields, schedules instructions, packs to 64-bit machine words, and validates/debug-dumps output.

**Important Symbols / Configuration**
- Register wrappers: `qpu_reg()`, `qpu_magic()`.
- NOP creation helpers: `v3d_qpu_nop()`, `vir_nop()`, `new_qpu_nop_before()`.
- Source assignment:
  - V3D 7.x: `v3d71_set_src()` uses per-src `raddr`.
  - V3D 4.2: `v3d42_set_src()` uses mux/raddr_a/raddr_b allocation rules.
  - Dispatcher: `set_src()`.
- MOV elimination:
  - `mov_src_and_dst_equal()` + version-specific checks.
  - `is_no_op_mov()` removes redundant MOVs with no side effects.
- Core lowering loop: `v3d_generate_code_block()` maps `QFILE_*` sources/dst through `temp_registers`, rewrites ldunif signaling (`ldunif` vs `ldunifrf` forms), assigns ALU write addresses, drops no-op MOVs.
- Final assembly: `v3d_vir_to_qpu()`
  - Recomputes uniform count from actual emitted usage.
  - Calls scheduler `v3d_qpu_schedule_instructions(c)`.
  - Appends trailing NOP on page-boundary end to avoid prefetch overrun.
  - Packs via `v3d_qpu_instr_pack()`, counts NOPs, optional debug dump (`v3d_dump_qpu()`), then `qpu_validate(c)`.

**Dependencies**
- `v3d_compiler.h` for IR, iteration macros, scheduling/validation hooks.
- `qpu_instr.h` and `qpu_disasm.h` for pack/unpack/disassembly and signal semantics.
- Directly depends on RA output (`temp_registers`) from `v3d_register_allocate()`.

**Integration Role**
- Bridge between virtual-register IR and final QPU binary stream.
- Ensures register assignments and signal encodings are legal per hardware version before execution.
- Owns final artifact fields (`c->qpu_insts`, `c->num_uniforms`, `c->nop_count`, failure status).

**Risks / Fragile Areas**
- Version split (4.2 mux model vs 7.x raddr model) is easy to break when adding new op/signal forms.
- `ldunif`/`ldunifrf` conversion correctness depends on destination register class assumptions from RA.
- No-op MOV deletion must preserve side effects (flags/pack/unpack/signal checks are critical).
- Pack failures set compilation failure late; upstream passes may appear fine until final encoding.

**Study Notes**
- Best mental model: RA chooses storage, this file materializes those choices into encoding bits.
- Follow `v3d_generate_code_block()` closely; it is the key per-instruction legalization point before scheduling/packing.
- Debug path (`reads_uniform()`, `v3d_dump_qpu()`) is useful for correlating binary instructions with uniform stream consumption.

