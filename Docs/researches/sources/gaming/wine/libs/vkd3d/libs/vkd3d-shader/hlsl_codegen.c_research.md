# Research: sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/hlsl_codegen.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/hlsl_codegen.c`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/hlsl_codegen.c/chunk-8e7a40f020f9-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/hlsl_codegen.c/chunk-8e7a40f020f9-00002-of-00003_research.md` |
| 3 | 524288-597343 | `Docs/researches/chunks/sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/hlsl_codegen.c/chunk-8e7a40f020f9-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-8e7a40f020f9-00001-of-00003`

## `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/hlsl_codegen.c` (chunk 1/3, bytes 0-262144)

### Purpose
This chunk contains a large part of the HLSL IR mid/lower pipeline: deref/index lowering, semantic/input/output copy materialization, control-flow normalization, copy propagation, vectorization, many profile-specific opcode lowerings, validation, liveness tracking, and early register allocation support.

### Important symbols and configuration
- `VKD3D_DECLARE_DEBUG_CHANNEL(copyprop)`: enables targeted tracing for copy-propagation behavior.
- `VKD3D_SM4_SIF_TEXTURE_COMPONENTS_SHIFT`: SM4 texture-component flag shift constant.
- D3D profile gates are pervasive:
  - `ctx->profile->major_version` and `ctx->profile->type` switch behavior for SM1/2/3/4+.
  - `ctx->compatibility_flags` affects legacy semantic mapping (`VFACE` handling).
- Core transform framework:
  - `hlsl_transform_ir()`, `hlsl_transform_ir_once()`, `replace_ir()`, `transform_derefs()`.
- Key lowering/optimization passes in this chunk:
  - Deref/path-to-offset helpers (`new_offset_from_path_index()`, `replace_deref_path_with_offset()`).
  - Input/output semantic splitting (`prepend_input_*`, `append_output_*`, `add_semantic_var()`).
  - Call/return lowering (`lower_calls()`, `lower_return()`).
  - Index lowering (`hlsl_lower_index_loads()`, `lower_index_load()`).
  - Resource/TGSM/store/interlocked lowering (`lower_resource_stores()`, `generate_interlocked_coords()`).
  - Copy propagation engine (`hlsl_copy_propagation_execute()` and supporting state/trace machinery).
  - Vectorization (`vectorize_exprs()`, `vectorize_stores()`).
  - Conditional flattening and switch normalization.
  - Many op lowerings (casts, div/mod, trunc, dot, trig, comparisons, discard transforms).
  - Liveness and temporary/register preparation (`compute_liveness*`, `allocate_*`).
- Data structures worth tracking:
  - `copy_propagation_state`, `copy_propagation_var_def`, component trace records.
  - `register_allocator` and `allocation` entries.

### Dependencies
- Internal headers and IR/type system:
  - `hlsl.h`, `vkd3d_shader_private.h`, `d3dcommon.h`.
- Heavy reliance on helper constructors and utilities:
  - `hlsl_block_add_*`, `hlsl_new_*`, `hlsl_clone_*`, `hlsl_src_*`, deref/type helpers.
- Uses project infra:
  - list/rbtree containers, assertions/macros, diagnostics (`hlsl_error`, `hlsl_warning`, `hlsl_fixme`).

### Integration role
This is a central backend bridge from parsed HLSL IR toward target-legal IR for DXBC/DXIL generation. It applies legality fixes, normalizations, and profile-dependent rewrites before final emission/allocation stages. Many later passes depend on invariants established here (e.g., lowered indices, split copies, non-recursive/no-call bodies, validated derefs).

### Risks and edge cases visible in this chunk
- Multiple `TODO/FIXME` paths indicate intentionally incomplete behavior:
  - Non-constant vector addressing, resource components inside structs, unsupported copy source node kinds, sampler-array cases for separated sampling.
- Many transformations assume previous passes ran correctly; violations often hit `VKD3D_ASSERT`/`vkd3d_unreachable()`.
- Copy propagation across control flow is conservative and complex; incorrect invalidation logic could silently miscompile.
- Conditional flattening rejects side effects and can emit hard errors if forced flattening conflicts with program behavior.
- Profile-specific lowering differences are subtle (SM1/2/3 vs SM4+), especially around `SLT/CMP`, truncation, discard semantics, and sampling forms.

### Study notes
- Read in this order for comprehension:
  1. IR traversal/replacement primitives (`hlsl_transform_ir`, `replace_ir`).
  2. Deref/index/resource lowering.
  3. Copy-propagation state machine and invalidation model.
  4. Vectorization passes.
  5. Control-flow lowering/flattening.
  6. Opcode lowerings by shader-model constraints.
  7. Liveness and allocator scaffolding.
- This chunk ends mid-function (`allocate_sincos_const_registers`), so register-allocation flow is incomplete in this view.

### Chunk 2: `chunk-8e7a40f020f9-00002-of-00003`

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

### Chunk 3: `chunk-8e7a40f020f9-00003-of-00003`

## `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/hlsl_codegen.c` (chunk `8e7a40f020f9-00003-of-00003`)

### Purpose
This chunk covers late-stage HLSL codegen for two major areas:
- SM4/SM5 reflection metadata (`RDEF`) emission.
- IR lowering/normalization pipeline for entry functions, including loop unrolling, intrinsic emulation, semantic/resource wiring, and final VSIR emission orchestration.

### Important symbols and configuration
- `sm4_data_type()`, `sm4_resource_type()`, `sm4_class()`, `sm4_base_type()`
  - Map internal HLSL type model to D3D reflection enums.
- `struct rdef_ctx`, `rdef_write_type()`, `sm4_generate_rdef()`
  - Build bytecode reflection tables (resources, cbuffers, variables, type descriptors, creator string).
  - Handles SM5+ header extensions (`TAG_RD11`, `TAG_RD11_REVERSE`, extra descriptor sizes, register space/id for 5.1+).
- Loop unrolling stack:
  - `loop_unrolling_unroll_loop()`, `unroll_loops()`, `identify_loop_limiters()`, `loop_unrolling_execute()`.
  - Uses synthetic vars (`broken`, `continued`) and repeated simplification/copy-prop to flatten loops.
  - SM1-specific limiter detection logic via `identify_limiter_uniform()` and `is_instr_constant_lt_var()`.
- Intrinsic lowering helpers:
  - `lower_countbits`, `lower_ctz`, `lower_f16tof32`, `lower_f32tof16`, `lower_find_msb`, `lower_isinf`.
  - Implemented by compiling internal helper HLSL snippets and replacing IR ops with calls.
- Main pipeline:
  - `process_entry_function()` performs most lowering/validation/optimization/register-prep passes.
  - `hlsl_emit_vsir()` validates profile attributes, prepares globals/entry/patch functions, allocates resources/registers, emits reflection (`ctab`/`rdef`) and backend VSIR (`sm1`/`sm4`).

### Dependencies and collaborators
- Strongly coupled to HLSL IR infrastructure:
  - Node/block APIs (`hlsl_block_*`, `hlsl_ir_*`, `replace_ir`, `hlsl_transform_ir`, `compute_liveness`, `dce`).
- Reflection/bytecode utilities:
  - `vkd3d_bytecode_buffer`, `put_u32`, `put_string`, `bytecode_align`, `set_u32`.
- Profile/version gates:
  - `hlsl_version_ge/lt`, `ctx->profile->type`, shader model major/minor.
- Resource model and register allocation:
  - Buffer/object allocators, semantic register assignment, descriptor/signature generation.

### Integration role
This is the “final shaping + emit” path from processed HLSL IR to:
- Validated, profile-conformant entrypoint IR.
- Allocated descriptors/registers/signatures.
- Reflection blobs (`RDEF`/`CTAB`).
- Target-specific VSIR for SM1 or SM4+ backends.

### Risks and fragile points
- Multiple `vkd3d_unreachable()` sites assume exhaustive enum coverage; new enum values can hard-fail.
- Reflection writer has explicit `FIXME` fields (unknown values, compile flags, multisample count, double defaults), which may cause compatibility gaps.
- Loop unrolling is complex and pass-order-sensitive; small IR shape changes can alter unroll success and limiter detection behavior.
- Internal-string intrinsic lowering depends on successful internal compile and exact type/component formatting.
- Many profile-dependent branches (SM1/2/3/4/5/5.1, shader-stage constraints) increase regression surface.

### Study notes
- Read `process_entry_function()` as the canonical pass order reference.
- Trace `loop_unrolling_execute()` with a sample `for` loop to understand `continue`/`break` rewriting and limiter inference.
- For reflection debugging, follow `sm4_generate_rdef()` offsets in order: header -> resources -> buffers -> vars -> type records -> creator.
- If investigating old-SM behavior, focus on the `profile->major_version < 4` branches and SM1 loop limiter comments.
