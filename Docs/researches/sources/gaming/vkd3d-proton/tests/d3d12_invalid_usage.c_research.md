# Research: sources/gaming/vkd3d-proton/tests/d3d12_invalid_usage.c

Source group: `group-018348-f7e7d26803ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/vkd3d-proton/tests/d3d12_invalid_usage.c`

- **Purpose**
  - Negative/edge-case validation tests for D3D12 API misuse: invalid resource barriers, invalid `CopyTextureRegion` parameters, and invalid UAV descriptor usage.
  - Captures where runtime validation is strict, lax, or behavior-changed across Windows/runtime versions.

- **Important symbols / configuration**
  - `recreate_command_list_()` + macro `recreate_command_list(...)`: resets allocator, recreates command list, and preserves callsite line numbers for assertions.
  - `test_invalid_resource_barriers()`: exercises barrier state mismatches, illegal state combinations, upload/readback transition rules, and `NULL` resource transitions.
  - `test_invalid_copy_texture_region()`: checks BC format block alignment constraints, footprint dimensions, row pitch alignment, and mip-level coordinate constraints.
  - `test_invalid_unordered_access_views()`: validates that compressed formats are rejected for buffer UAVs.
  - `todo ok(...)` marks known divergence/unimplemented validation paths.
  - `START_TEST(d3d12_invalid_usage)`: hooks into harness, enables debug layer, runs all subtests.

- **Dependencies**
  - `d3d12_crosstest.h` test harness helpers (`create_device`, `create_*_buffer`, `transition_resource_state`, `reset_command_list`, `check_*`, etc.).
  - D3D12 COM interfaces and HRESULT-based validation behavior.

- **Integration role**
  - Conformance guardrail for vkd3d-proton’s D3D12 behavior under invalid inputs.
  - Documents expected runtime/driver variability while still asserting hard failures where required.

- **Risks**
  - Assertions intentionally allow multiple HRESULTs in some cases (`S_OK` or `E_INVALIDARG`), so strictness can drift silently.
  - `todo` expectations indicate known gaps; these tests may not fail CI until promoted to strict `ok`.
  - Validation timing is mostly at `Close()`/execution, not at API callsite, which can obscure root cause during regressions.

- **Study notes**
  - BC formats enforce block-size alignment for region coords and dimensions even at tiny mip levels.
  - Upload/readback heaps have stricter legal state-transition patterns than default resources.
  - This file is a good map of “runtime accepts call but may reject command list close later” behavior.

---

## FILE: `sources/gaming/vkd3d-proton/tests/d3d12_mesh_shader.c`

- **Purpose**
  - Broad functional and state-validation suite for mesh/amplification shaders and mesh-related `ExecuteIndirect` paths.
  - Covers pipeline creation rules, rendering semantics, system values, clip/cull behavior, derivatives support, and device-generated command flows.

- **Important symbols / configuration**
  - **Feature gating**
    - `D3D12_FEATURE_D3D12_OPTIONS7` (`MeshShaderTier`) gates all mesh tests.
    - `D3D12_FEATURE_D3D12_OPTIONS9` gates derivatives test (`DerivativesInMeshAndAmplificationShadersSupported`).
    - vkd3d-proton-specific DGC gate: `VK_EXT_device_generated_commands`.
  - **Core test functions**
    - `test_mesh_shader_create_pipeline()`: legal/illegal PSO stream combinations (`MS` with/without `VS/PS/IA`).
    - `test_mesh_shader_rendering()`: rendering correctness, interface matching, culling, `SV_CullPrimitive`, `SV_ClipDistance`, system values, derivatives.
    - `test_mesh_shader_execute_indirect()`: `D3D12_INDIRECT_ARGUMENT_TYPE_DISPATCH_MESH` behavior and optional count buffer.
    - `test_mesh_shader_execute_indirect_state()`: indirect root constants/UAV binding state propagation into mesh path.
    - `test_amplification_shader()`: AS->MS payload forwarding and multi-workgroup dispatch behavior.
    - `test_amplification_shader_execute_indirect_state()`: AS path plus indirect state binding/count behavior.
  - **PSO construction pattern**
    - Repeated use of stream subobjects (`root signature`, `MS/PS/AS`, rasterizer/sample/blend/RT formats).
  - **Shader dependencies in-file**
    - Multiple `#include "shaders/mesh_shader/headers/*.h"` DXIL blobs define test kernels.

- **Dependencies**
  - `d3d12_crosstest.h` helpers for context setup, upload/readback, transitions, and validation.
  - `ID3D12Device2`, `ID3D12GraphicsCommandList6`, command signatures, and mesh shader-capable runtime/device.
  - Shader header artifacts generated elsewhere in the test asset pipeline.

- **Integration role**
  - High-value regression coverage for vkd3d-proton’s mesh/amplification translation path and D3D12 frontend correctness.
  - Validates both graphics output and UAV-side side effects, improving confidence across vendors/drivers.

- **Risks**
  - Some behavior is driver-sensitive (explicit note: interface matching issue on AMD D3D12 drivers).
  - Many branches are skip-gated by optional features/extensions, reducing effective coverage on limited hardware.
  - Expected-value loops for indirect tests depend on carefully bounded test vectors; modifications can introduce subtle indexing/expectation bugs.

- **Study notes**
  - Mesh pipeline accepts IA/topology subobjects but semantics are intentionally ignored in dispatch path.
  - Correct resource-state sequencing is central: most checks rely on explicit transitions before readback.
  - ExecuteIndirect tests are strong references for packing command buffers (`ByteStride`, root constants, UAV VA, count-buffer offsets).

