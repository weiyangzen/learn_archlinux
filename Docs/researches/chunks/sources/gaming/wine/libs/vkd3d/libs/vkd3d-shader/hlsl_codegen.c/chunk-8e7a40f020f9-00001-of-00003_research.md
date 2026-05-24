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
