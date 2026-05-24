# Research: sources/gaming/vkd3d-proton/tests/d3d12_shaders.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/vkd3d-proton/tests/d3d12_shaders.c`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/vkd3d-proton/tests/d3d12_shaders.c/chunk-969d36f3f05c-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/vkd3d-proton/tests/d3d12_shaders.c/chunk-969d36f3f05c-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/gaming/vkd3d-proton/tests/d3d12_shaders.c/chunk-969d36f3f05c-00003-of-00004_research.md` |
| 4 | 786432-1042097 | `Docs/researches/chunks/sources/gaming/vkd3d-proton/tests/d3d12_shaders.c/chunk-969d36f3f05c-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-969d36f3f05c-00001-of-00004`

## `sources/gaming/vkd3d-proton/tests/d3d12_shaders.c` (chunk `00001/00004`)

**Purpose**
- This chunk is a large shader-behavior conformance suite for the D3D12 test harness in `vkd3d-proton`.
- It validates pixel/compute shader instruction semantics, FP16/FP64 edge behavior, control flow, atomics, discard, constant buffer binding, and `SV_Position`/fragment coordinate behavior.
- It uses precompiled DXBC/DXIL blobs embedded as byte arrays and checks GPU output via readback buffers/textures.

**Important symbols and configuration**
- `test_fragment_coords()`: renders quads with varying `z/w`, reads back every pixel, and checks `SV_Position`-derived output (`x+0.5`, `y+0.5`, depth/w handling).
- `test_shader_instructions_dxil()`: focused DXIL compute tests around `f32->f16`, rounding modes, denorms, NaN/Inf handling, and native FP16 support.
- `struct test` arrays (multiple functions): central expected-value tables for semantic checks; include alternate accepted outputs and TODO gates.
- Feature gates:
- `D3D12_FEATURE_D3D12_OPTIONS4.Native16BitShaderOpsSupported`
- `D3D12_FEATURE_D3D12_OPTIONS.DoublePrecisionFloatShaderOps`
- Vulkan `VkPhysicalDeviceVulkan12Properties.shaderDenormPreserveFloat16` via `get_vulkan_device_properties2(...)`
- Skip/TODO controls:
- `skip(...)`, `todo_if(...)`
- `skip_on_warp`, `requires_fp64`, `requires_fp16_denorms`, `is_todo`, `is_mesa_bug`

**Dependencies**
- Relies heavily on `d3d12_crosstest.h` helpers:
- context setup (`init_test_context`, `init_compute_test_context`)
- pipeline/root-signature creation
- upload/default buffers and readback helpers
- command-list reset/state transitions
- assertion helpers (`ok`, `check_sub_resource_*`)
- Uses D3D12 API directly for root parameters, descriptor heaps, dispatch/draw, resource barriers.
- Mixed D3D12+Vulkan property querying indicates this file validates translation/runtime behavior, not just native D3D12 logic.

**Integration role**
- Serves as a regression and compatibility layer for shader translation correctness (DXBC/DXIL to backend), including vendor/driver divergences.
- Encodes known ambiguity/spec gray areas by accepting alternative outputs in selected tests.

**Risks and maintenance concerns**
- Embedded shader blobs are opaque and hard to review; source intent is only preserved in `#if 0` snippets.
- Many tests depend on exact bit patterns (NaN, denorm, RTZ/RTE behavior), so backend/compiler changes can cause noisy failures.
- Existing comments note unresolved behavior differences (Mesa ordered/unordered comparisons, FP16 rounding ambiguity).
- WARP/device-feature skips may mask regressions if CI coverage is uneven.

**Study notes**
- Best entry points in this chunk: `test_shader_instructions_dxil()` for FP16 semantics, `test_shader_instructions()` for broad opcode coverage.
- When extending tests, follow the established table-driven style and add explicit feature/driver gating to keep failures actionable.
- Chunk ends mid-function in `test_constant_buffer_relative_addressing()`, so full CB-relative-addressing logic is not visible yet.

### Chunk 2: `chunk-969d36f3f05c-00002-of-00004`

## `sources/gaming/vkd3d-proton/tests/d3d12_shaders.c` (CHUNK `00002/00004`)

### Purpose
This chunk is a dense conformance block for D3D12 shader behavior in `vkd3d-proton`, focused on:
- root constants / immediate constant buffers
- sampling (`Sample`, `SampleBias`, `SampleGrad`, `SampleLevel`)
- `Load`/`Gather`/comparison sampling on 2D/array/cube textures
- SRV component mapping and `GetDimensions`
- typed UAV read/write paths
- compute shader system values, TGSM, and UAV counters

### Important symbols and configuration
- Test entry points include:
  - `test_immediate_constant_buffer()`, `test_root_constants()`
  - `test_sample_instructions()`, `test_texture_ld()`
  - `test_gather()`, `test_gather_c()`, `test_sample_c_lz()`
  - `test_cube_maps()`, `test_resinfo()`, `test_srv_component_mapping()`
  - `test_typed_buffer_uav()`, `test_typed_uav_store()`
  - `test_compute_shader_registers()`, `test_tgsm()`
  - `test_uav_load()`, `test_cs_uav_store()`, `test_uav_counters()`, `test_decrement_uav_counter()`
- Many shaders are embedded as DXBC/DXIL bytecode arrays (`DWORD ..._code[]`), often with commented HLSL above for intent.
- Root-signature patterns used heavily:
  - descriptor tables for SRV/UAV/samplers
  - 32-bit root constants
  - CBV/UAV root descriptors
- Data-driven test tables (`tests[]`) encode expected colors/values for many sampler and UAV scenarios.

### Dependencies
- Relies on shared test harness utilities (e.g., `init_test_context`, `create_pipeline_state`, `upload_texture_data`, `check_sub_resource_*`, `get_*_readback_with_command_list`, `transition_resource_state`).
- Uses D3D12 API object lifecycle and barriers extensively.
- Uses vendor-condition helpers (`is_nvidia_device`, `is_amd_windows_device`, `bug_if`) and environment flags (`use_warp_device`).

### Integration role
- Acts as a regression net for translation/runtime correctness (D3D12 semantics through vkd3d-proton/Vulkan backend).
- Verifies both graphics and compute paths, especially edge semantics (LOD clamping, gather offsets, UAV counter behavior, typed UAV format handling).
- Encodes known vendor-specific exceptions to keep CI signal usable while still documenting divergence.

### Risks / fragility points
- Very stateful command-list sequencing; missed transitions/resets can create hard-to-debug false failures.
- Exact-value expectations (including packed integer color checks) are strict and sensitive to backend precision/rounding.
- Monolithic function size and repeated setup patterns increase maintenance cost and risk of copy/paste mistakes.
- Embedded shader blobs are hard to review; correctness depends on keeping blob/HLSL intent aligned.
- Some behavior is intentionally platform-specific (`bug_if`, WARP skip), so portability assumptions are limited.

### Study notes
- Start from the HLSL comments above each shader blob; they explain intent faster than decoding DXBC.
- Use the per-test `tests[]` tables as the semantic contract (inputs: sampler/UAV constants, expected outputs).
- Track root parameter indices carefully; many tests depend on exact binding slots and register spaces.
- For failures, first inspect resource state transitions + descriptor heap contents before shader logic.

### Chunk 3: `chunk-969d36f3f05c-00003-of-00004`

## Chunk Notes: `sources/gaming/vkd3d-proton/tests/d3d12_shaders.c` (bytes 524288–786432)

This chunk is a **mid-file slice** of the D3D12 shader conformance tests. It is mostly a dense suite of GPU-behavior checks built around precompiled shader blobs (DXBC and DXIL variants), with explicit resource-state transitions and readback-based assertions.

### Purpose in this chunk
- Validate shader/runtime correctness for:
  - Atomic ops (`Interlocked*`) in pixel and compute stages.
  - Buffer SRV interpretation (typed vs structured, offsets, element counts).
  - System-value semantics (`SV_InstanceID`, `SV_VertexID`, `SV_IsFrontFace`, `SV_Coverage`).
  - Pipeline state behavior (culling, sample mask, MSAA coverage).
  - Shader intrinsics (`GetRenderTargetSampleCount`, `Texture2DMS::GetSamplePosition`).
  - Mixed compute/graphics binding isolation (`test_separate_bindings`).

### Important symbols/configuration
- Major test entry points seen:
  - `test_atomic_instructions(bool use_dxil)`
  - `test_buffer_srv()`
  - `test_instance_id(bool use_dxil)`
  - `test_vertex_id(bool use_dxil)`
  - `test_face_culling(bool use_dxil)`
  - `test_separate_bindings()`
  - `test_sample_mask(bool use_dxil)`
  - `test_coverage(bool use_dxil)`
  - `test_shader_get_render_target_sample_count(bool use_dxil)`
  - `test_shader_sample_position(bool use_dxil)`
  - Start of `test_shader_eval_attribute(bool use_dxil)` appears at end.
- Companion wrappers select backend:
  - `*_dxbc()` and `*_dxil()` call shared `(..., bool use_dxil)`.
- Heavy use of static embedded shader bytecode arrays:
  - `*_code_dxbc[]` and `*_code_dxil[]` blobs switched by `use_dxil`.
- Root signature patterns:
  - Direct root CBV/SRV/UAV bindings.
  - Descriptor tables for SRV/UAV.
  - 32-bit root constants for test parameters.
- Validation method:
  - GPU execution (`DrawInstanced`, `Dispatch`, `ExecuteIndirect`) then readback (`get_*_readback...`) and `ok(...)` assertions.

### Dependencies and harness coupling
- Strong dependency on local test helpers and VKD3D test framework utilities:
  - `init_test_context`, `destroy_test_context`
  - `create_pipeline_state(_dxil)`, `create_compute_pipeline_state`
  - `transition_resource_state` / `transition_sub_resource_state`
  - `upload_buffer_data`, `upload_texture_data`
  - `check_sub_resource_uint`, `check_sub_resource_vec4`, `get_readback_*`
  - `context_supports_dxil`, `vkd3d_test_set_context`
- Direct D3D12 COM usage throughout (`ID3D12GraphicsCommandList_*`, `ID3D12Device_*`).

### Integration role
- Acts as a **regression and compatibility gate** for shader translation/runtime behavior (especially DXBC vs DXIL parity).
- Bridges graphics and compute paths in one file to catch state/binding bugs that only appear in mixed workloads.
- Verifies semantics that are often backend-sensitive (MSAA, front-face, system values, indirect draws, stream output).

### Risks / fragility points
- Embedded shader binaries are opaque and hard to maintain/debug.
- Many tests rely on exact expected bit patterns and specific sample behavior; backend/drivers may vary.
- High state-transition complexity raises risk of false failures if barriers or initial states drift.
- Chunk starts and ends mid-function, so some setup/teardown context is outside this view.

### Study notes
- Read each `test_*` in order as a self-contained scenario: setup → resource init → draw/dispatch → readback checks.
- Compare DXBC vs DXIL branches first; that split explains much of the file’s structure.
- Focus on expected arrays (`expected_*`) and assertion messages to understand intended semantics quickly.

### Chunk 4: `chunk-969d36f3f05c-00004-of-00004`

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
