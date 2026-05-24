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
