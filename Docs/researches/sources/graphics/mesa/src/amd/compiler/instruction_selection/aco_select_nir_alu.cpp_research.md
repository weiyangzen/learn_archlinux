# Research: sources/graphics/mesa/src/amd/compiler/instruction_selection/aco_select_nir_alu.cpp

Source group: `group-020723-191997b74717`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/compiler/instruction_selection/aco_select_nir_alu.cpp`

### Purpose
Implements AMD ACO instruction selection for NIR ALU ops.  
Core role: translate each `nir_alu_instr` into ISA-specific ACO IR (`SOP*`, `VOP*`, `VOP3P`, pseudos), with register-class aware lowering (SGPR/VGPR/lane-mask), bit-size handling, and GPU-generation-specific opcode selection.

### Important symbols and behavior
- `visit_alu_instr(...)`: main dispatcher; massive `switch (instr->op)` lowering NIR ops to ACO ops.
- `create_alu_builder(...)`: propagates NIR FP semantics (`no_contract`, `no_reassoc`, signed-zero/inf/nan preserve) into `Builder`.
- Source materialization helpers:
  - `get_alu_src(...)`, `get_alu_src_vop3p(...)`
  - `extract_8_16_bit_sgpr_element(...)`
  - Handle swizzles, constants, sub-dword packing/extraction, vector reconstruction.
- Emission helpers abstract encoding families:
  - `emit_sop2_instruction`, `emit_vop2_instruction`, `emit_vop3a_instruction`, `emit_vop3p_instruction`
  - `emit_comparison`, `emit_bitwise_logic`, `emit_bcsel`, `emit_idot_instruction`, etc.
- Precision/denorm-sensitive helpers:
  - `emit_scaled_op` and wrappers `emit_rcp/rsq/sqrt/log2`
  - GFX6 fallback lowering for missing f64 ops (`emit_trunc_f64`, `emit_floor_f64`).

### Configuration and feature gates
- Strong dependence on `ctx->program->gfx_level` / `ctx->options->gfx_level` for opcode legality and fast paths (GFX6–GFX12+).
- Uses `ctx->block->fp_mode` (rounding/denorm policies) and can set `program->needs_fp_mode_insertion`.
- Uses NIR metadata:
  - Divergence to choose SALU vs VALU paths.
  - Range/class analysis (`nir_unsigned_upper_bound`, `nir_analyze_fp_class`) for narrow/immediate optimizations.
- Tracks wrap semantics (`instr->no_unsigned_wrap` → `bld.is_nuw`).

### Dependencies and integration role
- Includes:
  - `aco_builder.h`, `aco_instruction_selection.h`, `aco_ir.h`
  - `nir_range_analysis.h`
- Depends on surrounding isel utilities (not defined here): `get_ssa_temp`, `emit_extract_vector`, `emit_split_vector`, `as_vgpr`, `convert_int`, `bool_to_*`, etc.
- Integration point: this is the ALU-lowering backend stage between NIR and final ACO machine-level IR selection.

### Risks / maintenance hotspots
- Very high branching complexity; correctness depends on subtle combinations of:
  - bit size, component count, reg class, divergence, and GPU generation.
- Many architecture-specific fallback paths (especially pre-GFX8/GFX9/GFX10/GFX11.5/GFX12) risk regressions when touching shared helpers.
- FP mode/NaN/denorm behavior is delicate; small opcode changes can break IEEE or shader-contract assumptions.
- Heavy pseudo-op usage (`p_extract`, `p_create_vector`, `p_as_uniform`) means later passes must preserve intended semantics.

### Study notes
- Read in layers:
  1. Helper emitters (`emit_*instruction`, conversions, packing/extraction).
  2. `visit_alu_instr` by op families (int arith, float arith, comparisons, packing/conversion).
  3. GFX gates and FP-mode conditionals.
- Build a quick mapping table: NIR op → emitted opcode family by `(bit_size, regclass, gfx_level)`.
- Pay extra attention to:
  - SGPR↔VGPR movement rules,
  - vop3p packed 16-bit paths,
  - scalar vs vector compare selection logic,
  - denorm scaling workaround logic in `emit_scaled_op`.

