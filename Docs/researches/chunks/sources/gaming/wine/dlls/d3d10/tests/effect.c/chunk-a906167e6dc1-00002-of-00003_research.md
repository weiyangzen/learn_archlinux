## Chunk Notes: `sources/gaming/wine/dlls/d3d10/tests/effect.c` (bytes `262144-524288`)

### Purpose
This chunk is a large conformance test segment for Wine’s D3D10 **Effect framework** behavior, focused on runtime state application, variable typing/storage, expression evaluation, and Windows-compat edge cases.

### Important symbols / configuration
- Core test entry points in this chunk:
  - `test_effect_state_group_defaults()`
  - `test_effect_scalar_variable()`, `test_effect_vector_variable()`, `test_effect_matrix_variable()`
  - `test_effect_resource_variable()`
  - `test_effect_annotations()`
  - `test_effect_optimize()`
  - `test_effect_shader_description()`, `test_effect_shader_object()`
  - `test_effect_pool()`
  - `test_effect_default_variable_value()`
  - `test_effect_raw_value()`
  - `test_effect_dynamic_numeric_field()`
  - `test_effect_index_expression()`
  - `test_effect_value_expression()` (continues past chunk end)
- Helper/utility symbols:
  - `set_test_matrix()`, `transpose_matrix()`, `compare_matrix()`
  - `test_scalar_methods()`, `test_scalar_array_methods()`
  - `test_vector_methods()`, `test_vector_array_methods()`
  - `test_matrix_methods()`, `test_matrix_array_methods()`
  - `get_effect_shader_resource_variable_()`
- Embedded compiled effect blobs (`DWORD` arrays):
  - `fx_test_resource_variable*`, `fx_test_annotations`, `fx_test_pool*`,
    `fx_test_effect_dynamic_numeric_field`, `fx_test_index_expression`,
    `fx_test_value_expression`, etc.
  - Preceded by `#if 0` HLSL source comments describing intended shaders/effects.
- Compatibility markers:
  - `todo_wine` blocks document known behavior mismatches vs native Windows.
  - Some dangerous tests are intentionally disabled via `if (0)` due to Windows crashes / OOB behavior.

### Dependencies
- Heavy COM/D3D10 API usage:
  - `ID3D10Effect*`, `ID3D10Device*`, shader/resource/sampler/state interfaces.
- Test harness macros/utilities:
  - `ok()`, `ok_()`, `skip()`, `todo_wine`, `winetest_push_context()`.
- External helpers (from same test suite, not shown in chunk):
  - `create_device()`, `create_effect()`, `create_effect_pool()`,
    `create_effect_texture_resource()`, `effect_get_d3d_buffer_size()`,
    vector/int setters.

### Integration role
- Acts as a regression/spec-lock test bed for Wine’s D3D10 effect subsystem.
- Verifies:
  - Type descriptors (`D3D10_EFFECT_TYPE_DESC`) and buffer layout/stride.
  - Cross-type conversions (float/int/bool behavior, especially bool as `-1` masks).
  - Pass `Apply()` side effects on device state (blend/depth-stencil/resources/samplers).
  - Dynamic pass fields and expression-driven state/shader index selection.
  - Pool/child-effect semantics and device ownership routing for pooled resources.
  - Optimization side effects (metadata/annotation stripping expectations).

### Risks / compatibility hotspots
- **Underspecified or contradictory behavior**:
  - Scalar array offset arguments appear ignored.
  - Vector array offsets are tested as active despite MSDN claims.
- **Bounds safety concerns**:
  - Comments indicate Windows accepts out-of-bounds array writes (disabled tests), implying potential memory corruption paths if replicated.
- **Behavior divergence already known**:
  - `todo_wine` around `QueryInterface` and post-`Optimize()` annotation stripping.
- **Binary blob maintenance risk**:
  - Large hardcoded FX binaries are hard to audit and regenerate; drift from documented `#if 0` HLSL is possible.
- **Chunk ends mid-test**:
  - `test_effect_value_expression()` is incomplete in this view; conclusions for later ops (after `p36`) require next chunk.

### Study notes
- Treat this file as a behavioral oracle for Wine D3D10 effect parity, not just unit tests.
- Focus review/debug on:
  - bool/int/float conversion rules (`-1` truth representation),
  - array offset semantics per method family,
  - pass expression interpreter correctness,
  - pool/child resource-device ownership.
- When changing effect internals, re-check all `todo_wine`/`if (0)` commented compatibility traps before enabling stricter validation.
