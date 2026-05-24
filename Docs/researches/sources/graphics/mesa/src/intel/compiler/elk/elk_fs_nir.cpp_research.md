# Research: sources/graphics/mesa/src/intel/compiler/elk/elk_fs_nir.cpp

Source group: `group-021497-eb629137a6bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/intel/compiler/elk/elk_fs_nir.cpp`

### Purpose
Core NIR-to-ELK FS backend lowering/emission unit. It walks NIR control flow and instructions and emits Intel EU/ELK IR (`elk_fs_inst`) for all graphics/compute stages (VS/TCS/TES/GS/FS/CS), including ALU lowering, intrinsics, texture/surface/global memory ops, system values, and stage-specific payload handling.

### Important symbols/configuration
- `nir_to_elk_state`: central translation state (`elk_fs_visitor`, `fs_builder`, SSA maps, resource metadata, cached system values).
- Entry pipeline:
  - `nir_to_elk()`
  - `emit_shader_float_controls_execution_mode()`
  - `fs_nir_setup_outputs()`, `fs_nir_setup_uniforms()`, `fs_nir_emit_system_values()`
  - `fs_nir_emit_impl()` → CFG walk (`fs_nir_emit_cf_list`, `fs_nir_emit_if/loop/block`, `fs_nir_emit_instr`)
- Stage dispatchers:
  - `fs_nir_emit_vs_intrinsic`, `fs_nir_emit_tcs_intrinsic`, `fs_nir_emit_tes_intrinsic`, `fs_nir_emit_gs_intrinsic`, `fs_nir_emit_fs_intrinsic`, `fs_nir_emit_cs_intrinsic`
- Major emitters:
  - `fs_nir_emit_alu()` (large opcode switch with many hardware-specific fast paths)
  - `fs_nir_emit_intrinsic()` (generic intrinsic lowering, memory/atomic/barrier/subgroup/etc.)
  - `fs_nir_emit_texture()`
  - `fs_nir_emit_surface_atomic()`, `fs_nir_emit_global_atomic()`
- Resource handling:
  - `elk_fs_bind_info`, `try_rebuild_resource()`, bindless vs BTI source selection.
- System value setup helpers:
  - sample position/id/mask, subgroup invocation, workgroup ID, helper invocation derivation.
- Key configuration/compat points:
  - pervasive `devinfo->ver`/platform checks
  - float control mode translation (`elk_rnd_mode_from_nir`)
  - dispatch width constraints (`limit_dispatch_width`) for unsupported SIMD paths.

### Dependencies
- Internal backend: `elk_fs.h`, `elk_fs_builder.h`, `elk_nir*.h`, `elk_eu.h`
- NIR core/intrinsics/search helpers
- Mesa util helpers (`u_math`, `bitscan`)
- Relies on many earlier NIR lowering passes (numerous `UNREACHABLE("should be lowered")` assumptions).

### Integration role
Bridges optimized/lowered NIR to backend IR consumed by later ELK FS passes (copy-prop, scheduling, register allocation, codegen). This file is the semantic pivot where shader-stage abstraction becomes Intel message opcodes, payload conventions, and hardware-specific execution details.

### Risks
- Heavy architecture-conditional logic; easy regression when adding new generations/features.
- Correctness depends on prior NIR passes; missing pass ordering can trigger `UNREACHABLE`.
- Subtle boolean/predicate behavior on old gens (<=5) and SIMD32 limitations.
- Complex memory/message lowering (SSBO/UBO/A64/SLM/scratch atomics) with alignment/bit-size corner cases.
- Resource reconstruction (`try_rebuild_resource`) handles only restricted expression forms; fallback behavior must remain valid.
- FS helper/demote/terminate handling is flag/predicate sensitive and easy to mis-handle.

### Study notes
- Start from `nir_to_elk()` to understand ordering guarantees.
- Read stage intrinsic handlers next to map payload conventions per shader stage.
- Then focus on `fs_nir_emit_alu()` and `fs_nir_emit_intrinsic()` for opcode coverage and hardware quirks.
- Track `devinfo->ver` branches while reading; many behaviors are generation-specific.
- Cross-check every “should be lowered” path with preprocess/postprocess NIR pipeline when debugging.

