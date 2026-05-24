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
