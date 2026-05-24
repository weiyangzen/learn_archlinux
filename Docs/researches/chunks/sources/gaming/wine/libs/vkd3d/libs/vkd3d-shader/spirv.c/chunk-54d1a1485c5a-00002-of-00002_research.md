## `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/spirv.c` (chunk `54d1a1485c5a-00002-of-00002`)

### Purpose
This chunk is the core VSIR-to-SPIR-V lowering path for:
- Resource/image declaration and access (SRV/UAV, raw/structured, typed, combined sampler).
- Arithmetic, conversion, comparison, derivative, control-flow, and wave/quad intrinsics.
- Shader-phase handling (notably hull shader phases), IO declaration emission, and final SPIR-V module generation/validation.

### Important Symbols / Configuration
- Resource/type plumbing:
  - `spirv_compiler_get_image_type_id()`
  - `spirv_compiler_emit_resource_declaration()`
  - `spirv_compiler_emit_combined_sampler_declarations()`
  - `struct vkd3d_shader_image`, `spirv_compiler_prepare_image()`
- Instruction lowering:
  - Dispatcher: `spirv_compiler_handle_instruction()`
  - Arithmetic/maps: `spirv_compiler_map_alu_instruction()`, `spirv_compiler_emit_alu_instruction()`, `spirv_compiler_emit_ext_glsl_instruction()`
  - Texture/image ops: `spirv_compiler_emit_ld()`, `spirv_compiler_emit_sample*()`, `spirv_compiler_emit_gather4()`
  - Memory/atomic: `spirv_compiler_emit_sync()`, `spirv_compiler_emit_atomic_instruction()`, `spirv_compiler_emit_uav_counter_instruction()`
  - Control flow: `spirv_compiler_emit_branch()`, `spirv_compiler_emit_switch()`, `spirv_compiler_emit_return()/emit_retc()`
  - Wave/quad intrinsics: `spirv_compiler_emit_wave_*()`, `spirv_compiler_emit_quad_*()`
- Final pipeline:
  - `spirv_compiler_generate_spirv()`
  - `spirv_compile()` entrypoint (after `vsir_program_transform()` and normalization asserts)

### Dependencies and External Contracts
- Heavy reliance on SPIR-V builder helpers (`vkd3d_spirv_build_op_*`, type/capability getters).
- VSIR model and opcode semantics (`vsir_*`, `vkd3d_shader_instruction`, register types/swizzles/write masks).
- Descriptor metadata (`vkd3d_shader_descriptor_info1`, `shader_interface.combined_samplers`, descriptor arrays).
- Target environment/extensions drive behavior (`spirv_compiler_is_opengl_target`, extension checks, capability enables).

### Integration Role
This is the backend translation engine between normalized VSIR and output SPIR-V binary/text:
- Consumes declarations/instructions from `vsir_program`.
- Builds global declarations, per-instruction SPIR-V ops, phase functions, entry/main wrappers.
- Performs optional validation/dump and emits final shader blob for runtime consumption.

### Risks / Edge Cases Seen in Chunk
- Multiple explicit `FIXME`/error paths: unsupported stream-out multi-stream, unsupported op variants/types, some non-kernel SPIR-V gaps emulated manually.
- Driver workarounds are embedded (e.g., mask shift counts to 5 bits, signed component for gather on Nvidia, vector texel requirement for Mesa).
- Feature gating is strict; unsupported extension/capability paths can hard-fail compilation.
- Raw/structured/UAV counter logic is complex and split across storage image vs SSBO vs atomic-counter backends, increasing regression risk.
- Some behaviors are approximation-based (e.g., sample positions comment notes correctness only for standard sample locations).

### Study Notes
- Read this chunk as layered architecture:
  1. Descriptor/resource declaration.
  2. Per-op lowering helpers grouped by semantic domain.
  3. Central opcode dispatcher.
  4. Module assembly + validation.
- For debugging wrong shader behavior, start at `spirv_compiler_handle_instruction()` and follow the specific opcode emitter.
- For resource bugs, trace symbol table lookup paths:
  - `spirv_compiler_find_resource()`
  - `spirv_compiler_find_combined_sampler()`
  - `spirv_compiler_prepare_image()`
- For target-specific failures, inspect capability/extension enable points and OpenGL/Vulkan branch paths.
