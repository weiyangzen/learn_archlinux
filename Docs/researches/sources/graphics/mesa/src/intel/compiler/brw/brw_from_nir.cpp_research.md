# Research: sources/graphics/mesa/src/intel/compiler/brw/brw_from_nir.cpp

Source group: `group-021475-bb3fc74cd54b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/intel/compiler/brw/brw_from_nir.cpp`

**Purpose**
- Core NIR-to-Intel-BRW lowering/translation pass: walks NIR CFG/instructions and emits BRW IR (`brw_builder`) for all shader stages.
- Handles ALU, control flow, intrinsics, texture ops, memory ops, stage payload decoding, and hardware-generation-specific message encoding.
- Entry point is `brw_from_nir(brw_shader *s)`.

**Important symbols / configuration**
- `nir_to_brw_state`: per-run state (`brw_shader`, `nir`, `devinfo`, builder, SSA value tables, bind metadata, cached system values).
- SSA mapping helpers: `get_nir_src`, `get_nir_def`, `get_nir_write_mask`, plus bind metadata (`brw_bind_info`).
- Top-level emit pipeline:
  - CFG: `brw_from_nir_emit_impl` → `emit_cf_list` → `emit_if` / `emit_loop` / `emit_block`.
  - Instr: `brw_from_nir_emit_instr` dispatches by NIR instr type.
- Stage-specific intrinsic emitters:
  - VS/TCS/TES/GS/FS/CS: `brw_from_nir_emit_*_intrinsic`.
  - RT/bindless and task/mesh paths included (`brw_from_nir_emit_bs_intrinsic`, `brw_from_nir_emit_task_mesh_intrinsic`).
- Memory path: `brw_from_nir_emit_memory_access` builds logical memory sends (LSC/HDC, typed/untyped/shared/scratch/global/SSBO/image).
- Texture path: `brw_from_nir_emit_texture` builds sampler logical op with payload packing and bindless/bound surface selection.
- System value setup prepass: `brw_from_nir_emit_system_values` caches values like sample pos/id, helper invocation, workgroup id.
- Float controls: `emit_shader_float_controls_execution_mode` emits shader-level rounding/denorm mode control.
- Debug/testing toggles:
  - `INTEL_DEBUG(DEBUG_ANNOTATION)` for instruction annotation.
  - `ENABLE_TEST_DISPATCH_PACKING` runtime packing assertion path.

**Dependencies**
- Internal Intel compiler stack: `brw_shader.h`, `brw_builder.h`, `brw_eu.h`, `brw_sampler.h`, `brw_nir.h`.
- NIR core/intrinsics metadata (`nir.h`, `nir_intrinsics.h`, search helpers).
- Device-specific behavior via `intel_device_info` and many `devinfo->ver / verx10` conditionals.
- Utility libs (`u_math`, `bitscan`, `lut`) and GLSL type metadata.

**Integration role**
- Central backend bridge between NIR mid-end and later BRW backend phases (`brw_shader_phase_update(..., BRW_SHADER_PHASE_AFTER_NIR)`).
- Populates shader outputs/prog_data side effects (e.g., FS bary/pull usage flags, CS barrier/systolic flags, clip/cull masks).
- Encodes many hardware workarounds and platform restrictions directly at lowering time.

**Risks / sharp edges**
- Heavy generation-dependent payload bitfield decoding (especially FS/GS/TCS, Xe2+/Xe3 paths); easy to regress with new HW layouts.
- Many correctness assumptions enforced by `UNREACHABLE`/asserts rely on prior NIR passes (if lowering pipeline changes, failures can be hard).
- Scalar-vs-vector handling (`is_scalar`, dispatch width, regioning) is subtle; wrong stride/offset behavior can silently degrade codegen.
- Memory fence/interlock semantics are complex and stage-dependent; ordering bugs are high impact.
- Block memory ops split/packing logic and bit-size expansion/shrink paths are dense and architecture-sensitive.
- Texture payload packing is opcode-specific and easy to mismatch with sampler descriptor expectations.

**Study notes**
- Read in this order for comprehension:
  1. `brw_from_nir` and `nir_to_brw_state`.
  2. CFG emission (`emit_cf_list`, `emit_if`, `emit_loop`).
  3. ALU emission (`prepare_alu_destination_and_sources`, `brw_from_nir_emit_alu`).
  4. Intrinsic dispatcher + per-stage intrinsic handlers.
  5. Memory (`brw_from_nir_emit_memory_access`) and texture (`brw_from_nir_emit_texture`) backends.
- Track where prog_data flags are mutated during emission; these affect later lowering/generation.
- For bug hunts, start by stage path and intrinsic/opcode family, then verify `devinfo` branch taken and payload/register interpretation.

