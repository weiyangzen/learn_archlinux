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
