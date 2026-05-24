# Research: sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/glsl.c

Source group: `group-020266-5d6c938e6121`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/glsl.c`

### Purpose
Implements a VSIR-to-GLSL backend for `vkd3d-shader`: it transforms normalized shader IR instructions and metadata (signatures, descriptors, bindings) into GLSL 4.40 source text. It is explicitly marked as unsupported/fragile at runtime.

### Important symbols and configuration
- `struct vkd3d_glsl_generator`: central generation state (`program`, output buffer/cache, shader stage prefix, limits, interface/offset/sampler metadata, error state).
- `glsl_compile(...)`: entrypoint; runs IR transform + temp allocation, asserts required normalization flags, then emits GLSL.
- Stage naming:
  - `shader_glsl_get_prefix()` maps shader types to `vs/ps/cs/...`.
  - `shader_glsl_init_limits()` sets per-stage register limits (notably only vertex/pixel/compute supported here).
- Instruction lowering:
  - `vkd3d_glsl_handle_instruction()` dispatches VSIR opcodes to emitters (`shader_glsl_binop`, `shader_glsl_sample`, `shader_glsl_ld`, control flow emitters, etc.).
  - Unsupported ops go through `shader_glsl_unhandled()` and set failure.
- Resource/type mapping:
  - `shader_glsl_get_resource_type_info()` defines coord size/array/shadow/type suffix for resource kinds.
  - Combined sampler naming via `shader_glsl_print_combined_sampler_name()`.
- Declarations and interfaces:
  - `shader_glsl_generate_*_declaration(s)` for UAV/CBV/combined samplers and IO.
  - Interstage block path vs direct `layout(location=...)` path controlled by `interstage_input/output`.
- Bit-level semantic preservation:
  - `shader_glsl_print_bitcast()`, `shader_glsl_print_assignment_ext()` use `floatBitsToInt/Uint` and reverse to preserve D3D integer semantics in `vec4` temp model.
- Global flags:
  - `shader_glsl_handle_global_flags()` supports early depth test flag, ignores some flags, errors on unknown flags and denormal controls.

### Dependencies
- Internal VKD3D shader infrastructure from `vkd3d_shader_private.h`:
  - VSIR program/instruction model, descriptor scan info, signature metadata, iterator APIs.
  - String buffer/cache utilities.
  - Error/message reporting (`vkd3d_shader_verror`), assertions, logging macros.
  - Interface/binding/offset extension structs (`vkd3d_find_struct`).
- Assumes prior normalization (`VSIR_NORMALISED_SM6`, descriptor info available, no modifiers).

### Integration role
- This file is the GLSL backend stage after IR normalization/allocation, before final shader code handoff (`vkd3d_shader_code_from_string_buffer`).
- Consumes compile-time interface binding metadata to map D3D-like descriptors into GLSL bindings (including combined resource+sampler model).
- Bridges D3D semantics (`SV_*`, register model, typed resources/UAVs, sample mask) into GLSL constructs.

### Risks and limitations
- Backend is intentionally labeled unsupported; many paths are hard-fail/internal-error.
- Feature coverage gaps:
  - Descriptor indexing (`rel_addr` in descriptors) unsupported.
  - Many shader stages/versions and interpolation/precision modes partially handled.
  - Denormal mode controls unsupported in target GLSL environment.
- Binding constraints are strict:
  - Assumes descriptor set `0`, binding count `1`, no descriptor offsets for several resources.
- Semantic mismatch risk:
  - Heavy float/int bitcast strategy can be brittle if assumptions about register typing/swizzles differ.
  - Comparison sampler/resource compatibility is validated but limited.

### Study notes
- Good first reading path:
  1. `glsl_compile()` lifecycle.
  2. `vkd3d_glsl_generator_generate()` scaffold (`#version`, declarations, main loop).
  3. `vkd3d_glsl_handle_instruction()` opcode coverage map.
  4. Descriptor declaration/binding resolution helpers (`*_get_*_binding`, `*_generate_*_declaration`).
- To extend backend safely:
  - Add opcode lowering in dispatcher + emitter.
  - Add resource/type mapping updates in `shader_glsl_get_resource_type_info()`.
  - Ensure type-preserving conversions remain consistent with `vsir_data_type`.
  - Add explicit error paths when GLSL target cannot express semantics.

