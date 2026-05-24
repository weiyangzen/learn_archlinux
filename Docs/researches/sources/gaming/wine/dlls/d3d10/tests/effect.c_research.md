# Research: sources/gaming/wine/dlls/d3d10/tests/effect.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/d3d10/tests/effect.c`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/d3d10/tests/effect.c/chunk-a906167e6dc1-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/dlls/d3d10/tests/effect.c/chunk-a906167e6dc1-00002-of-00003_research.md` |
| 3 | 524288-530784 | `Docs/researches/chunks/sources/gaming/wine/dlls/d3d10/tests/effect.c/chunk-a906167e6dc1-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-a906167e6dc1-00001-of-00003`

### Chunk Notes: `sources/gaming/wine/dlls/d3d10/tests/effect.c` (bytes `0-262144`, partial file)

**Purpose**
- This chunk is a conformance-heavy Wine test suite for D3D10 Effects (`ID3D10Effect*` APIs), validating metadata reflection, variable/type behavior, pass/shader behavior, and state object application.
- It verifies both success paths and invalid/null-object behavior (`E_FAIL`, `E_INVALIDARG`, `D3DERR_INVALIDCALL`).

**Important symbols and configuration**
- Utility helpers:
  - `create_device()` tries `HARDWARE -> WARP -> REFERENCE`.
  - `create_effect()` / `create_effect_pool()` use `data[6]` as byte size (important for packed DWORD blobs).
  - `effect_get_d3d_buffer_size()` reflects constant buffer byte width.
- Reflection/type tests:
  - `test_effect_constant_buffer_type()`
  - `test_effect_variable_type()`
  - `test_effect_variable_member()`
  - `test_effect_variable_element()`
  - `test_effect_variable_type_class()`
  - `test_effect_constant_buffer_stride()`
  - `test_effect_get_variable_by()`
- Pass/shader/state tests:
  - `test_effect_local_shader()`
  - `test_effect_state_groups()` (starts here; truncated in this chunk)
- Embedded precompiled effect blobs:
  - `fx_test_evtc[]`, `fx_local_shader[]`, `fx_test_state_groups[]`
  - Used to lock expected behavior independent of runtime compiler variability.

**Dependencies**
- Headers: `d3d10.h`, `d3dcompiler.h`, `wine/test.h`, plus `math.h`, `float.h`.
- Relies on COM-style D3D10 interfaces (`ID3D10Effect*`, `ID3D10Device*`, shader/state interfaces).
- Uses Wine test macros (`ok`, `skip`, `todo_wine`) as assertion/reporting framework.

**Integration role**
- Acts as regression safety net for Wine’s D3D10 effect subsystem:
  - Type/class mapping (`D3D10_SVC_*`, `D3D10_SVT_*`)
  - Constant-buffer packing/stride semantics
  - Variable lookup by name/semantic/index
  - Pass state mask and `Apply()` side effects
  - Shader linkage descriptors, inline shader handling, and signature reflection.

**Risks / fragile areas**
- Hardcoded expected offsets/sizes/stride values can be brittle if parser/packing behavior changes.
- Behavior around invalid/null objects is heavily asserted; subtle API compatibility differences can cause widespread failures.
- Uses precompiled blobs: good for determinism, but opaque and hard to debug when failures occur.
- Contains disabled paths and platform caveat comments (e.g., known crash scenario on W7/DX10 for `GetPassByName(valid_technique, NULL)`).
- Includes `todo_wine` for signature system-value behavior, indicating known divergence.

**Study notes**
- Key design pattern: D3D10 “null object” returns for out-of-range queries, then methods return `E_FAIL`.
- Semantic lookup is treated case-insensitively in many checks.
- Constant buffer packing tests (`packoffset`, structs, arrays) are central to correctness.
- `test_effect_local_shader()` is especially useful for understanding pass shader binding forms:
  - No shader set
  - Explicit `NULL`
  - Anonymous inline compiled shader
  - Named shader variable / array element shader index
  - Stream-output declaration reflection.
- This chunk ends mid-`test_effect_state_groups()`; final state-group assertions and cleanup are in later chunks.

### Chunk 2: `chunk-a906167e6dc1-00002-of-00003`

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

### Chunk 3: `chunk-a906167e6dc1-00003-of-00003`

### `sources/gaming/wine/dlls/d3d10/tests/effect.c` (CHUNK `a906167e6dc1-00003-of-00003`)

- **Purpose**: Final portion of Wine’s D3D10 effect test suite. It validates late-stage effect behaviors, especially `fx_4_1` compilation/loading constraints, runtime pass application side effects, and effect compiler output structure (techniques + constant buffer enumeration).
- **Important symbols/configuration**:
  - `test_effect_fx_4_1()`: Compiles minimal `technique10/pass` source with profile `"fx_4_1"` via `D3DCompile`, then loads via `create_effect`; expects success.
  - `test_effect_fx_4_1_blend_state()`: Compiles a top-level `BlendState` source with `"fx_4_1"`; `create_effect` is expected to fail (`E_FAIL`), capturing unsupported/invalid effect-state pattern.
  - `test_effect_compiler()`: Uses `D3D10CompileEffectFromMemory` on:
    - `empty_effect` (`technique10 {};`) and
    - `empty_buffer` (two `cbuffer`s, one empty),
    then checks `ID3D10Effect_GetDesc()` counts and constant-buffer names/order (`$Globals`, `cb1`, `cb2`).
  - Preceding lines in this chunk also assert math-expression-driven blend factors after `pass->Apply()` (`logf/log10f/exp2f`) and default OM blend/sample state expectations.
  - `START_TEST(effect)`: Registers and runs this file’s full test matrix; this chunk adds the final three calls (`test_effect_fx_4_1`, `test_effect_fx_4_1_blend_state`, `test_effect_compiler`).
- **Dependencies**:
  - D3D10/D3DCompiler APIs: `D3DCompile`, `D3D10CompileEffectFromMemory`, `ID3D10Effect*`, `ID3D10Device*`, effect/constant-buffer descriptors.
  - Local test infrastructure/helpers: `create_device()`, `create_effect()`, `ok()`, `skip()`.
  - COM lifetime handling through `Release()` and refcount assertions.
- **Integration role**:
  - Serves as compatibility/behavior conformance coverage for Wine’s D3D10 effect implementation.
  - Bridges shader/effect compilation outputs to runtime effect object semantics and descriptor metadata.
  - Ensures this behavior is continuously exercised by the central `START_TEST(effect)` entrypoint.
- **Risks/fragility**:
  - Exact float equality checks on computed blend factors can be brittle across compiler/libm/runtime differences.
  - Tests assume deterministic constant-buffer ordering and presence of synthetic `$Globals`.
  - Heavy reliance on exact HRESULTs (`S_OK`, `E_FAIL`) may fail if implementation returns alternate-but-reasonable codes.
  - Resource-leak sensitivity: strict device refcount checks can fail on hidden ownership changes.
- **Study notes**:
  - This chunk is the suite “tail”: profile-specific behavior (`fx_4_1`) plus compiler metadata sanity checks.
  - Good anchor points for further tracing: `create_effect()` implementation and effect parser handling of state objects in `fx_4_1`.
