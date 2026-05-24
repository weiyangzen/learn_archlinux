# Research: sources/gaming/wine/dlls/d3dx9_36/tests/effect.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/d3dx9_36/tests/effect.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/d3dx9_36/tests/effect.c/chunk-e49423e44c11-00001-of-00002_research.md` |
| 2 | 262144-463626 | `Docs/researches/chunks/sources/gaming/wine/dlls/d3dx9_36/tests/effect.c/chunk-e49423e44c11-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e49423e44c11-00001-of-00002`

### CHUNK Notes: `sources/gaming/wine/dlls/d3dx9_36/tests/effect.c` (bytes 0–262144, partial)

**Purpose**
- This chunk is a large Wine conformance test suite for `d3dx9` effect APIs (`ID3DXEffect`, compiler, pool, state application, preshader behavior).
- It validates native-like behavior for parameter typing/conversion, handle lookup, pass state side effects, error codes, and COM refcounting.

**Important symbols / configuration**
- Numeric comparison helpers: `compare_uint()`, `compare_float()` (ULP-based float checks).
- Type conversion helpers: `get_int()`, `get_float()`, `get_bool()`, `set_number()`.
- Key constants:
  - `EFFECT_PARAMETER_VALUE_ARRAY_SIZE` = 48 (buffer safety for matrix/vector tests).
  - `INT_FLOAT_MULTI` = `255.0f` and inverse for special int<->float packing semantics.
- Blob/test matrix setup:
  - `test_effect_parameter_value_blob_*` + `test_effect_parameter_value_result_*`.
  - `test_effect_parameter_value_data[]` aggregates float/int/object/special datasets.
- Shader-bytecode position constants for binary blob checks:
  - `TEST_EFFECT_STATES_VSHADER_POS`
  - `TEST_EFFECT_PRESHADER_VSHADER_POS`
  - `TEST_EFFECT_PRESHADER_VSHADER_LEN`
- Expected preshader output tables:
  - `test_effect_preshader_op_expected[]`
  - `test_effect_preshader_fvect_v[]`
  - `test_effect_preshader_bconsts[]`
- The chunk ends mid-function (`test_effect_preshader_compare_pbool_consts_`), so later logic is not visible yet.

**Dependencies**
- Wine test framework: `wine/test.h` (`ok`, `todo_wine`, `skip`, context push/pop).
- D3D9 / D3DX9 COM APIs: device creation, effects, shader constants, render/sampler/light states.
- Win32 APIs for temp files/dirs and window creation (`CreateWindowA`, `CreateFileA`, etc.).
- `initguid.h` and `d3dx9.h` types/enums/constants.

**Integration role**
- Acts as regression/conformance coverage for Wine’s `d3dx9_36` implementation against native D3DX behavior.
- Exercises both source-based and precompiled effect blobs, including edge-case API call patterns and invalid-call handling.
- Validates state lifecycle semantics around `Begin` / `BeginPass` / `EndPass` / `End`, including what is restored and what is not.

**Risks / fragility**
- Highly brittle binary-blob fixtures and hardcoded bytecode offsets; easy to break if compiler output format assumptions shift.
- Refcount assertions are strict and environment-sensitive.
- Some invalid-call tests are intentionally skipped because native crashes on null pointers (documented in comments).
- Platform differences exist (`sin/cos` expectations vary by arch, guarded with `#if __x86_64__` and `todo_wine`).
- Very large monolithic test functions make maintenance and pinpoint debugging harder.

**Study notes**
- Read in layers:
  1. Helper conversion/comparison utilities.
  2. Generic parameter test harness (`test_effect_parameter_value_*` getters/setters).
  3. Focused behavioral tests (`test_effect_states`, variable-name lookup, compiler/pool creation).
  4. Preshader validation helpers and expected tables.
- Track how each setter path computes `expected_value`; this encodes implicit D3DX conversion rules.
- `todo_wine` markers indicate known Wine/native divergences and are useful for prioritizing implementation gaps.

### Chunk 2: `chunk-e49423e44c11-00002-of-00002`

## `sources/gaming/wine/dlls/d3dx9_36/tests/effect.c` (chunk `00002/00002`)

### Purpose
This chunk is a deep conformance suite for **D3DX9 effect runtime behavior**, focused on preshaders, parameter propagation, pass/technique validation, cloning, state manager callbacks, parameter blocks, shared effect-pool state, and refcount/lifetime semantics. It validates both expected success paths and historically buggy/native-quirk paths.

### Important symbols and configuration
- Core preshader/effect tests:
  - `test_effect_preshader()`
  - `test_effect_preshader_ops()` with manually patched FXLC opcodes (`div`, `cmp`) in `test_effect_preshader_ops_blob`.
  - `test_effect_out_of_bounds_selector()`
  - `test_effect_commitchanges()`
  - `test_effect_preshader_relative_addressing()`
- Parameter usage/introspection:
  - `test_isparameterused_children()`
  - `test_isparameterused_param_with_children_()`
  - `test_effect_isparameterused()`
- Custom state manager harness:
  - `struct test_manager`, `struct test_state_manager_update`
  - `test_process_set_state()` and full `ID3DXEffectStateManagerVtbl` implementation
  - `test_effect_state_manager()` compares observed updates against `expected_updates[]`
- Cross-instance / shared state:
  - `test_cross_effect_handle()`
  - `test_effect_shared_parameters()` with `ID3DXEffectPool`
  - `test_effect_shared_parameters_blob`
- Pass/technique/shader edge tests:
  - `test_effect_get_pass_desc()`
  - `test_effect_unsupported_shader()`
  - `test_effect_null_shader()`
  - `test_effect_find_next_valid_technique()`
- Cloning and lifetime:
  - `test_effect_clone()`
  - `test_refcount()`
  - `test_effect_parameter_block()`
- File/include pipeline:
  - `d3dxinclude_open()/close()`, `test_create_effect_from_file()`
- Feature flags and variants:
  - `D3DXFX_DONOTSAVESTATE`, `D3DXFX_NOT_CLONEABLE`, `D3DXFX_LARGEADDRESSAWARE`
  - `#if D3DX_SDK_VERSION >= 27` gate for `test_effect_set_raw_value()`

### Dependencies
- Direct3D 9 / D3DX9 COM APIs (`IDirect3DDevice9`, `ID3DXEffect`, `ID3DXEffectPool`, `ID3DXEffectStateManager`)
- Wine test framework (`ok`, `todo_wine`, `skip`, `winetest_push_context`)
- Window/device bootstrap helpers from surrounding test infrastructure (`create_device`, file helpers, etc.)
- Heavy use of binary effect blobs compiled/embedded in-source.

### Integration role
- This is the **back half** of the file’s test coverage and is wired into `START_TEST(effect)`.
- It provides regression guards for Wine’s d3dx9 effect implementation against native D3DX semantics, including many corner cases that are not obvious from API docs.

### Risks and fragility
- Hardcoded blob offsets/opcodes and bytecode comparisons are brittle to toolchain/blob regeneration.
- Many assertions depend on exact float bit-pattern behavior (NaN/INF/sign-zero), which can vary by backend/driver.
- Several native quirks/crashes are documented with `if (0)` blocks and `todo_wine`; behavior is intentionally non-uniform across environments.
- Tests depend on mutable global device state (lights/samplers/render states), so ordering and cleanup are critical.

### Study notes
- Read this chunk by subsystem:
  1. Preshader correctness (`test_effect_preshader*` family).
  2. Parameter usage semantics (`IsParameterUsed` + cross-effect handles).
  3. Runtime state flow (`CommitChanges`, selector/out-of-bounds, state manager recording).
  4. Object lifecycle (`CloneEffect`, refcount, parameter blocks, lost-device behavior).
  5. Compilation/loading paths (file includes, unsupported/null shaders, technique validation).
- The strongest implementation clues are in expected tables (`expected_updates`, constant masks, expected float bit patterns). These encode the intended contract more precisely than comments.
