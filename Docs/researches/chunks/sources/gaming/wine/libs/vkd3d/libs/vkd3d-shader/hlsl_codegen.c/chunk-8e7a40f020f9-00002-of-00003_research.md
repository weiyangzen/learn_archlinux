## `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/hlsl_codegen.c` (chunk 2/3)

### Purpose in this chunk
Core middle-stage/lower-stage of HLSL codegen:
- Allocates registers for constants, temps, semantics, buffers/resources/TGSM/streams.
- Validates shader attributes and primitive/patch semantics.
- Runs IR cleanup/constant folding/simplification passes.
- Lowers IR to VSIR for both SM1 and SM4+ backends.
- Builds reflection/descriptors metadata (CTAB for SM1, resource declarations/descriptors for SM4+).

### Important symbols and configuration
- Register allocation:
  - `allocate_const_registers()`, `allocate_temp_registers()`, `allocate_semantic_registers()`
  - `allocate_buffers()`, `allocate_objects()`, `allocate_tgsms()`, `allocate_stream_outputs()`
- Buffer packing/validation:
  - `hlsl_calculate_buffer_offsets()`, `validate_buffer_offsets()`
  - Enforces `packoffset()` alignment/overlap rules and consistent manual vs automatic packing.
- Attribute parsing/validation:
  - `parse_*_attribute()` for `numthreads`, tessellation attrs, `maxvertexcount`, etc.
  - `validate_hull_shader_attributes()` ensures required hull attributes and consistency.
- IR transforms:
  - `remove_unreachable_code()`
  - `simplify_exprs()`, `hlsl_run_folding_passes()`, `hlsl_run_const_passes()`
- VSIR generation:
  - SM1 path: `sm1_generate_vsir_*`
  - SM4+ path: `sm4_generate_vsir_*`
  - Shared helpers for deref-to-register mapping, swizzle/writemask mapping, opcode emission.
- Reflection/descriptor metadata:
  - SM1 CTAB: `ctab_write_uniforms()`, `ctab_write_type()`
  - SM4+: `sm4_get_extern_resources()`, declaration emitters, `generate_vsir_descriptors()`.

### Dependencies and integration role
- Depends on:
  - HLSL IR types/nodes (`hlsl_ir_*`, deref/path/type helpers).
  - Shader model semantic mapping (`sm1_*`, `sm4_*` mapping helpers).
  - VSIR program/operand/instruction APIs (`vsir_program_*`, `vsir_*_init`).
  - Error/logging/reporting (`hlsl_error`, `hlsl_warning`, `hlsl_fixme`, `TRACE`).
- Integration:
  - Sits between semantic/type-checked IR and backend bytecode emission (`tpf_compile()` path).
  - Produces both executable IR (VSIR) and reflection/binding metadata used by downstream runtime/driver interfaces.

### Risks and notable edge cases
- Many explicit `FIXME`/`hlsl_fixme` paths indicate partial feature coverage:
  - Some casts/double handling, generic sampler lowering, resinfo for buffers, non-uniform sampler/resource cases, certain barrier/loop/addressing constraints.
- Model/profile-sensitive behavior is dense; subtle regressions likely if changing:
  - SM1 vs SM4+ semantic/register rules.
  - 5.0 vs 5.1 resource id/index behavior.
  - UAV index constraints in pixel shaders and stream output limits.
- Packing/allocation correctness is critical:
  - Overlap detection relies on reservation and bind-count logic.
  - Matrix/component ordering differences (default-value reading order vs normal order) are easy to break.
- Boolean normalization path (`MOVC` for user inputs) is semantically important and non-obvious.

### Study notes
- Best reading order for this chunk:
  1. Allocation and validation (`allocate_*`, `parse_*`, `validate_*`).
  2. IR simplification pipeline (`hlsl_run_const_passes()` and callees).
  3. SM1 VSIR emission flow (`sm1_generate_vsir()` down to per-instruction translators).
  4. SM4 VSIR emission flow (`sm4_generate_vsir()` + resource/sample/store translators).
  5. Reflection/descriptor output (CTAB and `generate_vsir_descriptors()`).
- Pay attention to where `ctx` mutable state is set and later consumed (`thread_count`, tessellation fields, `patch_constant_func`, register ids/counts, global flags).
