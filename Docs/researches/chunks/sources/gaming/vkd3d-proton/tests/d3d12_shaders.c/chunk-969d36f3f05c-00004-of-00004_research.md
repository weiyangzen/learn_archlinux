## CHUNK Notes — `sources/gaming/vkd3d-proton/tests/d3d12_shaders.c` (chunk `...00004-of-00004`)

### Purpose
This chunk is the tail of a D3D12 shader conformance test file. It validates shader semantics and backend behavior (DXBC vs DXIL) for:
- attribute evaluation (`EvaluateAttributeAtSample`, `EvaluateAttributeCentroid`),
- `GetDimensions`/`bufinfo` behavior across SRV/UAV buffer types,
- register-space/root-signature binding correctness,
- constant-buffer root binding modes,
- UAV coherence/thread-group memory model behavior,
- specific instruction behavior (`msad`),
- interpolation/type edge cases,
- derivative hoisting/compiler optimization safety,
- root constant indexing behavior.

### Important symbols/configuration
- Common switch: `use_dxil` (runtime selects DXIL bytecode blobs vs DXBC blobs).
- Large embedded shader blobs:
  - `*_code_dxbc[]` and `*_code_dxil[]` for VS/PS/CS variants.
- Bytecode wrappers: `const D3D12_SHADER_BYTECODE ... = { ptr, size };`
- Test entry wrappers:
  - `test_*_dxbc()` / `test_*_dxil()` call common `test_*(bool use_dxil)`.
- Notable test functions in this chunk:
  - `test_shader_eval_attribute()`
  - `test_bufinfo_instruction()`
  - `test_register_space()`
  - `test_constant_buffers()`
  - `test_memory_model_uav_coherent_thread_group()`
  - `test_instruction_msad()`
  - `test_varying_nointerpolation_mixed_type()`
  - `test_derivative_hoisting()`
  - `test_root_constant_indexing()`
- Explicit expectations encoded as constants/tables:
  - `tests[]` matrix in `test_bufinfo_instruction()`
  - `expected_result` vectors/scalars in each test.
- Frequent root-signature config details:
  - descriptor tables with explicit `RegisterSpace`/`ShaderRegister`,
  - mixed root params (`CBV`, `SRV`, `UAV`, `32BIT_CONSTANTS`),
  - static sampler usage (`space12`, `s1`) in register-space test.

### Dependencies and helpers
- Heavy Direct3D 12 API usage: PSO creation, descriptors (SRV/UAV/CBV), command list dispatch/draw, barriers.
- Relies on test harness utilities (from same test framework), e.g.:
  - `init_test_context`, `init_compute_test_context`, `destroy_test_context`
  - `create_root_signature`, `create_*_buffer`, `upload_*`
  - `transition_resource_state`, `reset_command_list`
  - `get_*_readback`, `check_sub_resource_*`, `read_uav_counter`
  - assertion/log helpers: `ok`, `skip`, `bug_if`, `todo_if`.
- Pulls prebuilt shader headers in a few tests:
  - e.g. `cs_msad.h`, `vs_varying_mixed.h`, `ps_derivative_hoisting.h`, etc.

### Integration role
This chunk provides many callable test cases exported as `test_*` functions. It is part of the repository’s GPU backend validation surface and is designed to detect semantic or driver/backend regressions by comparing rendered/compute outputs against expected values.

### Risks / fragility points
- Embedded bytecode blobs are opaque and hard to maintain; source/HLSL drift risk.
- Backend divergence is explicitly acknowledged:
  - DXIL pipeline creation may return `E_INVALIDARG` where DXBC succeeds (`test_root_constant_indexing`).
- Vendor/runtime-specific deviations are tolerated in places (`todo_if`, `bug_if`, vendor checks).
- Memory-model/coherency tests are sensitive to subtle barrier/cache behavior.
- Extensive manual resource state transitions increase chance of silent misuse if modified.

### Study notes
- Use HLSL snippets in `#if 0` blocks as canonical intent for each blob.
- `test_bufinfo_instruction()` is a compact reference for SRV/UAV view-shape semantics (`raw`, `structured`, `typed`, stride/count interactions).
- `test_register_space()` is a strong example of advanced register-space binding across CBV/SRV/UAV/sampler/static sampler.
- Pattern for most tests:
  1. init context/root signature/PSO,
  2. create + bind resources/descriptors,
  3. draw/dispatch,
  4. transition + readback,
  5. assert expected values.
