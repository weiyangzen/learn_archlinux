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
