# Research: sources/gaming/vkd3d-proton/tests/d3d12_bindless.c

Source group: `group-018343-169744e6aa92`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/vkd3d-proton/tests/.gitignore`

**Purpose**
- Ignores built test executables for the `tests/` suite so local/build artifacts are not tracked.

**Important symbols/config**
- Entries: `/d3d12`, `/d3d12_invalid_usage`, `/vkd3d_api`, `/vkd3d_common`, `/vkd3d_shader_api`.

**Dependencies / integration role**
- Tied to the test build outputs from this repository’s test targets.

**Risks**
- If test binary names change, stale artifacts may start showing as untracked files until this list is updated.

**Study notes**
- Useful quick map of major test binaries expected from this test tree.

---

## `sources/gaming/vkd3d-proton/tests/d3d12.c`

**Purpose**
- Main entrypoint for the D3D12 test binary; initializes function pointers/device context and dispatches all tests listed in `d3d12_tests.h`.

**Important symbols/config**
- `VKD3D_DBG_CHANNEL` set to `VKD3D_DBG_CHANNEL_API`.
- `VKD3D_TEST_DECLARE_MAIN` enables test main wiring via `d3d12_crosstest.h`.
- Dynamically loads D3D12 APIs with `get_d3d12_pfn(...)`.
- Initializes runtime behavior with:
  - `parse_args`
  - `enable_d3d12_debug_layer`
  - `enable_feature_level_override`
  - `vkd3d_set_running_in_test_suite`
  - `init_adapter_info`
- Optional disabled Agility SDK debug-layer exports (`D3D12SDKVersion`, `D3D12SDKPath`) behind `#if 0`.

**Dependencies**
- `d3d12_crosstest.h` test harness utilities and global PFN storage.
- `vkd3d_device_vkd3d_ext.h`, `vkd3d_command_list_vkd3d_ext.h`.
- `d3d12_tests.h` macro-driven test declaration and invocation list.

**Integration role**
- Central orchestrator for all D3D12 testcase functions across files (including bindless/clear suites).

**Risks**
- Missing function pointer resolution can break broad test coverage early.
- Global init order matters; wrong ordering can cause misleading failures across unrelated tests.

**Study notes**
- The `decl_test` macro is used twice: once for prototypes, once for execution (`run_test(x)`), making `d3d12_tests.h` the authoritative test registry.

---

## `sources/gaming/vkd3d-proton/tests/d3d12_bindless.c`

**Purpose**
- Stress-tests bindless resource access behavior across SRV/UAV/CBV/sampler paths, shader models (SM5.1, SM6.6), DXBC vs DXIL codegen, counters, descriptor aliasing, huge descriptor spaces, and vendor-specific divergence.

**Important symbols/config**
- `VKD3D_DBG_CHANNEL_API`.
- Repeated use of very large descriptor ranges/heaps (`UINT_MAX`, `64*1024`, up to `1,000,000` descriptors).
- SM6.6 gating via `ID3D12Device_CheckFeatureSupport(...D3D12_FEATURE_SHADER_MODEL...)`.
- Root-signature flags for direct heap indexing:
  - `D3D12_ROOT_SIGNATURE_FLAG_CBV_SRV_UAV_HEAP_DIRECTLY_INDEXED`
  - `D3D12_ROOT_SIGNATURE_FLAG_SAMPLER_HEAP_DIRECTLY_INDEXED`
- Precompiled shader blobs included from `shaders/bindless/headers/*.h`.
- Key test families:
  - `test_bindless_heap_sm66_uav_counter`, `test_bindless_heap_sm66`
  - `test_bindless_srv_*`, `test_bindless_samplers_*`
  - `test_bindless_full_root_parameters_sm51`
  - `test_bindless_cbv_*`, `test_bindless_uav_*`, `test_bindless_uav_counter_*`, `test_bindless_bufinfo_*`
  - `test_divergent_buffer_index_varying` (AMD-specific behavior probe)

**Dependencies**
- Heavy reliance on `d3d12_crosstest.h` helpers (`init_compute_test_context`, `create_*`, transitions, readback/check helpers).
- Depends on runtime DXIL support check (`context_supports_dxil`).
- Uses vendor/device detection helpers (`is_amd_vulkan_device`, `is_amd_windows_device`, etc.).

**Integration role**
- Validates correctness of vkd3d-proton’s descriptor indexing and bindless emulation paths under realistic and pathological patterns used by games/drivers.

**Risks**
- Very large descriptor heap use can expose driver limits/perf instability.
- Multiple tests encode known compiler/driver quirks (e.g., DXC CBV non-uniform issue; AMD-special divergent behavior), so expected behavior is intentionally vendor-conditional.
- Frequent command list resets/readbacks make ordering and barrier correctness critical; subtle regressions can masquerade as shader issues.

**Study notes**
- Good file for understanding practical bindless edge cases: descriptor aliasing, mixed view types over shared tables, UAV counter behavior, and huge-range metadata handling.
- The expected-value math in loops documents intended semantic interpretation better than comments alone.

---

## `sources/gaming/vkd3d-proton/tests/d3d12_clear.c`

**Purpose**
- Comprehensive validation of D3D12 clear operations for DSV/RTV/UAV across formats, dimensions, mip/layer subsets, rect clears, extreme numeric values, deferred-clear tracking, aliasing barriers, and enhanced barriers.

**Important symbols/config**
- `VKD3D_DBG_CHANNEL_API`.
- Major test groups:
  - `test_clear_depth_stencil_view`
  - `test_clear_render_target_view`
  - `test_clear_view_extreme_values` + RTV/UAV wrappers
  - `test_clear_unordered_access_view_buffer`
  - `test_clear_unordered_access_view_image`
  - `test_uav_clear_exhaustive_descriptors`
  - `test_clear_uav_mismatch_heap`
  - `test_deferred_clears`
  - `test_deferred_clears_dsv_layout`
- Exercises typed/typeless, integer/float/snorm/unorm encodings, NaN/Inf/FLT_MAX conversion behavior.
- Includes explicit vendor-quirk guards (`bug_if(...)`) for NVIDIA/AMD/Adreno behavior differences.
- Uses legacy barriers and enhanced barriers (`ID3D12Device10`, `ID3D12GraphicsCommandList7`, `D3D12_BARRIER_*`) when available.

**Dependencies**
- `d3d12_crosstest.h` utility layer for resource creation, state transitions, readback, comparison.
- Shader headers for deferred-clear draw validation (`shaders/clear/headers/*`).
- Format support probing via `CheckFeatureSupport(D3D12_FEATURE_FORMAT_SUPPORT, ...)`.

**Integration role**
- Acts as regression net for clear-path correctness, especially where vkd3d-proton may optimize/defer clears or translate tricky clear semantics to Vulkan operations.

**Risks**
- Enormous combinatorial space; failures can be highly platform-specific and non-deterministic without strict state management.
- Precision/tolerance-sensitive comparisons in packed/float formats can be brittle across drivers.
- Deferred clear and aliasing interactions are easy regression points when changing barrier/layout tracking logic.

**Study notes**
- This file is a primary reference for expected clear semantics under edge conditions.
- The exhaustive descriptor and deferred-clear tests are especially valuable when touching descriptor virtualization, clear fallback paths, or barrier promotion logic.

