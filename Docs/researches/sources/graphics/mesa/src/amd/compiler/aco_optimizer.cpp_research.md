# Research: sources/graphics/mesa/src/amd/compiler/aco_optimizer.cpp

Source group: `group-020717-7a82c76a906c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/amd/compiler/aco_optimizer.cpp`

**Purpose**
- Implements the ACO mid/late optimizer for AMD GPU IR, focused on ALU/pseudo instruction simplification, constant/literal handling, operand modifier propagation, instruction combining (MAD/FMA/med3/etc.), address-offset folding, and dead-code-aware rewrites.
- Central entry point is `aco::optimize(Program* program)`, which orchestrates multiple passes over all blocks/instructions.

**Important symbols and configuration**
- `ssa_info`: per-temp lattice/metadata (`label`, aliased `val/temp/phys_reg`, `parent_instr`) tracking constants, copy-prop temps, physregs, extract state, canonicalization, uniform bool/bitwise state, etc.
- Label system (`Label` enum + masks like `temp_labels`, `val_labels`, `canonicalized_labels`) drives propagation legality and aliasing.
- `opt_ctx`: optimizer state (`program`, `fp_mode`, `uses`, `info`, temporary instruction buffers, `replacement_instr` map, pre-combine snapshots).
- ALU abstraction:
  - `alu_opt_op`: normalized operand with extract/neg/abs/f16<->f32/DPP metadata.
  - `alu_opt_info`: normalized instruction form (`opcode`, `format`, defs/operands/modifiers) used for gather/validate/rebuild.
  - Core helpers: `alu_opt_gather_info()`, `alu_opt_info_is_valid()`, `alu_opt_info_to_instr()`.
- Hardware/ISA gating appears throughout via `program->gfx_level`, `program->dev` capabilities, `fp_mode` (denorm/rounding), format checks (`VOP*`, `SDWA`, `DPP*`, `SOP*`).

**Dependencies**
- Internal ACO IR and builder APIs: `aco_ir.h`, `aco_builder.h`, opcode/format/type metadata (`instr_info`, helpers like `can_use_input_modifiers`, `opcode_supports_dpp`, `get_swapped_opcode`, etc.).
- Mesa utilities: `util/half_float.h` for fp16 conversions, `util/memstream.h` for validation error printing.
- Uses dead-code analysis (`dead_code_analysis`) and many ACO helper predicates (`is_phi`, `is_dead`, instruction-class checks).

**Integration role in compiler pipeline**
- Runs as a whole-program IR optimizer after instruction selection-ish IR exists but before final RA-sensitive cleanup.
- Pass flow in `optimize()`:
  1. Forward labeling/propagation (`label_instruction`).
  2. Loop-header phi operand renaming (`rename_loop_header_phis`).
  3. Constant rematerialization per block.
  4. Combination pass (`combine_instruction`) + replacement insertion.
  5. Backward selection/DCE pass (`select_instruction`).
  6. Literal application and late opcode/packing tweaks (`apply_literals`, `opt_fma_mix_acc`).
- Frequent `validate_opt_ctx()` checks (debug-gated) enforce consistency between `ctx.info`, `ctx.uses`, and actual IR.

**Key optimization families**
- Constant folding/packing/literal sharing (`optimize_constants`, literal bus constraints).
- Input/output modifier motion across producers/consumers (`combine_operand`, `backpropagate_input_modifiers`, clamp/omod transforms).
- Pattern-based fusion (`match_and_apply_patterns`) for MAD/FMA, min/max/med3, bitwise idioms, add/sub carry forms, shifts-to-mad, etc.
- Memory address folding: SMEM/MUBUF/MTBUF/SCRATCH base+offset combine (`parse_base_offset`, `smem_combine`).
- Pseudo op canonicalization (`p_create_vector`, `p_split_vector`, `p_extract`, `p_insert`, uniform-bool rewrites).
- GFX-specific rewrites (DPP/SDWA legality, SOPC→SOPK, fma_mix tuning, fp64 neg/abs lowering).

**Risks / correctness sensitivities**
- High complexity and many architecture-specific legality gates; missed/incorrect gate can silently emit invalid ISA forms.
- FP behavior is delicate: denorm/rounding/NSZ/NaN/Inf flags are explicitly checked but easy to regress in future edits.
- Use-count bookkeeping (`ctx.uses`) must stay exact during rewrites; many transforms depend on single-use assumptions.
- `replacement_instr` and pre-combine rollback logic add mutation complexity across passes.
- Comment at top says “4 phases,” but implementation executes more distinct stages; documentation drift risk.

**Study notes**
- Best reading order:
  1. Data model: `Label`, `ssa_info`, `opt_ctx`, `alu_opt_op`, `alu_opt_info`.
  2. Conversion pipeline: `alu_opt_gather_info` → `alu_opt_info_is_valid` → `alu_opt_info_to_instr`.
  3. Pass drivers: `label_instruction`, `combine_instruction`, `select_instruction`, `apply_literals`, `optimize`.
  4. Then pattern callbacks/macros and specialized transforms (`apply_output_*`, memory offset folds).
- For debugging regressions, enable `DEBUG_VALIDATE_OPT` and inspect `validate_opt_ctx()` failures first; it localizes many state-sync bugs quickly.

