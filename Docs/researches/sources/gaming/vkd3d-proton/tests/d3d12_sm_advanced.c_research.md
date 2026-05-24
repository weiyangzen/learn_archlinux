# Research: sources/gaming/vkd3d-proton/tests/d3d12_sm_advanced.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/vkd3d-proton/tests/d3d12_sm_advanced.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/vkd3d-proton/tests/d3d12_sm_advanced.c/chunk-7e0901465ffa-00001-of-00002_research.md` |
| 2 | 262144-324186 | `Docs/researches/chunks/sources/gaming/vkd3d-proton/tests/d3d12_sm_advanced.c/chunk-7e0901465ffa-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-7e0901465ffa-00001-of-00002`

## `sources/gaming/vkd3d-proton/tests/d3d12_sm_advanced.c` (chunk `00001/00002`)

**Purpose**
- Large D3D12 shader-model conformance/regression test suite for advanced SM features (SM 6.2 through 6.8), primarily validating DXIL behavior as implemented by vkd3d-proton and underlying Vulkan drivers.
- Exercises compute and graphics paths, descriptor modes, atomics, wave ops, derivatives, barycentrics, FP16/FP64/denorm handling, advanced texture ops, and AMD WMMA FP8 paths.

**Important symbols / configuration**
- Core test entry points in this chunk include:
`test_shader_sm66_64bit_atomics`, `test_shader_sm66_compute_derivatives`, `test_shader_sm66_wave_size`, `test_shader_sm66_quad_op_semantics`, `test_sv_barycentric`, `test_shader_fp16`, `test_shader_sm62_denorm`, `test_shader_sm66_packed`, `test_shader_sm64_packed`, `test_shader_waveop_maximal_convergence`, `test_shader_sm65_wave_intrinsics`, `test_shader_sm66_is_helper_lane`, `test_advanced_cbv_layout`, `test_denorm_behavior(_dxbc/_dxil)`, `test_sm67_*`, `test_sm68_*`, and WMMA test functions.
- Heavy capability gating via `ID3D12Device_CheckFeatureSupport`:
`D3D12_FEATURE_SHADER_MODEL`, `D3D12_FEATURE_D3D12_OPTIONS{,1,3,4,9,11,14,21}`, plus root-signature version checks.
- Extensive use of embedded shader bytecode headers under `shaders/sm_advanced/headers/*.h`.
- Frequent explicit skip paths (`skip(...)`) for unsupported features to keep suite portable across devices/drivers.
- Uses vendor/runtime workarounds (`vkd3d_mute_validation_message`, NV-specific branches, TODO/BUG guards) where behavior differs from spec or tooling.

**Dependencies**
- Internal test framework helpers from `d3d12_crosstest.h` and vkd3d extension headers.
- D3D12 objects and helper constructors: root signatures, PSOs, descriptor heaps, upload/default textures/buffers, state transitions, readback helpers.
- Vendor/implementation probes: `is_nvidia_device`, `is_vkd3d_proton_device`, `is_amd_windows_device`, extension checks (`VK_EXT_shader_float8`, `VK_EXT_device_generated_commands`), and AGS extension interface (`ID3D12DeviceExt3`).

**Integration role**
- Acts as a high-value compatibility net for dxil-spirv translation and backend correctness.
- Encodes expected semantics for edge-case behavior (wave convergence, helper lanes, denorm modes, typed/raw atomics, integer sampling border behavior, dynamic texture offsets, SM6.7/6.8 new ops).
- Provides regression anchors for driver/compiler-version-sensitive behavior (explicit comments tie tests to observed AMD/NV/DXC behavior).

**Risks / fragility**
- Some tests intentionally rely on underspecified or UB-adjacent behavior (notably helper-lane and quad/wave control-flow cases), so cross-vendor variance is expected.
- Hardcoded expected values for numerics and bitwise packing can fail with small backend semantic shifts.
- Validation-message muting can hide genuine regressions if used too broadly.
- Embedded raw DXIL blobs and shader-header coupling make maintenance harder when shader compiler behavior changes.
- Chunk ends mid-function (`test_wmma_fp32_fp8_special_conversions`), so full WMMA conversion coverage is incomplete in this view.

**Study notes**
- Read by feature cluster: atomics -> wave ops -> texture ops -> FP/denorm -> WMMA.
- Track the gating pattern first; most test intent is “if capability X exists, semantic Y must hold.”
- The WMMA section includes local FP8 conversion helpers (`float_to_fp8`, `bf8` variants, quant helpers) that serve as reference models for expected outputs.
- For debugging regressions, compare failures against device path branches (DXIL support, vendor checks, extension checks) before assuming shader logic error.

### Chunk 2: `chunk-7e0901465ffa-00002-of-00002`

## `sources/gaming/vkd3d-proton/tests/d3d12_sm_advanced.c` (CHUNK `chunk-7e0901465ffa-00002-of-00002`)

### Purpose
This chunk is a dense set of conformance/regression tests for advanced D3D12 shader behavior in `vkd3d-proton`, focused on:
- FP8/BF8 conversion edge cases.
- WMMA (wave matrix) data layout, transpose, extraction/insertion, element-wise ops, and allocation behavior.
- Vendor/runtime-specific paths (AMD AGS-dependent WMMA, NVIDIA NVX CUBIN import, Vulkan float8 extension interactions).
- Vertex-instance nonuniform input workarounds in VS with stream output validation.

### Important Symbols / Configuration
- Test entry points:
  - `test_wmma_matrix_length`
  - `test_wmma_extract_insert`
  - `test_wmma_lds_transpose`
  - `test_wmma_lds_layout`
  - `test_wmma_copy_transpose`
  - `test_wmma_alloca`
  - `test_wmma_layout_assumptions`
  - `test_wmma_special_conversions`
  - `test_wmma_element_wise`
  - `test_ags_float8_conversion`
  - `test_vs_instance_input_nonuniform_workarounds`
  - `test_nvx_cubin`
- Utility symbol:
  - `cmp_8bit` for `qsort` validation of unordered extraction mappings.
- Common root-signature pattern:
  - Multiple UAV/SRV root params; one UAV often in `RegisterSpace = 0x7fff0ade` (special/internal binding path).
- Capability guards and skips:
  - `is_vkd3d_proton_device`, `is_amd_windows_device`
  - `device_supports_wmma_fp8`, `device_supports_wmma_fp8_native`
  - `is_vk_device_extension_supported(..., "VK_EXT_shader_float8")`
- Validation noise suppression:
  - `vkd3d_mute_validation_message("10163", ...)` / unmute around WMMA/FP8 PSO creation.
- Shader blobs are embedded via `#include "shaders/sm_advanced/headers/...h"` and fed to `create_wmma_pso(...)`.

### Dependencies
- D3D12 test harness helpers:
  - Context lifecycle: `init_compute_test_context`, `init_test_context`, `destroy_test_context`, `reset_command_list`.
  - Resource helpers: `create_default_buffer`, `create_upload_buffer`, `create_default_texture2d`.
  - Readback helpers: `get_buffer_readback_with_command_list`, `get_texture_readback_with_command_list`, `get_readback_*`.
  - State/barrier helpers: `transition_resource_state`, `uav_barrier`.
- Numeric conversion helpers:
  - `float_to_half`, `half_to_float`, `fp8_to_float`, `bf8_to_float`, `float_to_fp8`, `float_to_bf8`, `quant_fp8`, `quant_fp16`, `quant_fp16_fp8`.
- Vendor extension interfaces:
  - `ID3D12DeviceExt`, `ID3D12GraphicsCommandListExt` for NVX binary import/image view handle and cubin launch path.

### Integration Role
- Acts as backend-validation coverage for shader translation/runtime correctness where behavior is highly device- and extension-dependent.
- Encodes expected divergences using `todo_if`/`bug_if` rather than hard-failing unsupported or known-bug paths.
- Bridges high-level shader semantics to low-level GPU behavior via explicit readback assertions, making regressions visible in CI across vendors and drivers.

### Risks / Fragility
- Heavy hardware specificity:
  - Many tests only meaningful on AMD AGS-capable paths; some are RDNA4-assumption checks.
  - NVX cubin path is NVIDIA-specific and relies on nonstandard interfaces.
- Exact float equality in many asserts can be brittle across driver/compiler differences.
- Known undefined/unstable semantics are present:
  - NaN/Inf conversion behavior differences.
  - WMMA thread mapping noted as “not well defined”.
  - `TIMES` opcode behavior explicitly inconsistent on AMD.
- Validation muting around message `10163` may hide real regressions if issue context changes.

### Study Notes
- Read each test together with its paired shader header (`cs_wmma_*`, `cs_ags_float8_conversion`, `vs_instance_input_nonuniform_workarounds`, `cubin`) to map expected buffer layout to shader outputs.
- Track which assertions are strict vs `todo_if`/`bug_if`; this indicates intended conformance vs acknowledged cross-driver gaps.
- Pay attention to output buffer packing offsets (for example mixed FP32/FP8 regions) since many checks rely on manual index math.
- This chunk begins mid-function (tail of FP32->FP8 checks), so full conversion-test setup is in the previous chunk.
