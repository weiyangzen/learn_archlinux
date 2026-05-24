## `sources/gaming/vkd3d-proton/tests/d3d12_resource.c` (chunk `dd1330fcb01a-00002-of-00002`)

### Purpose
This chunk contains stress/behavioral tests for D3D12 resource allocation and descriptor usage edge cases:
- Verifies MSAA allocation alignment behavior via `GetResourceAllocationInfo`.
- Runs an intentional “use-before-alloc / in-flight descriptor swap” stress scenario (`test_use_before_alloc_stress`).
- Checks buffer creation validity with `ALLOW_RENDER_TARGET` vs `ALLOW_DEPTH_STENCIL` flags (`test_buffer_rtv_dsv_usage`).

### Important Symbols and Configuration
- `D3D12_DEFAULT_MSAA_RESOURCE_PLACEMENT_ALIGNMENT` is asserted for MSAA 2D texture allocations.
- `test_use_before_alloc_stress`:
  - `early_resources[256]` and `late_resources[256]`, each buffer is `2 * 1024 * 1024` bytes with UAV usage.
  - Root descriptor table has two ranges (`SRV`, `UAV`) with `NumDescriptors = 1000000` each.
  - Descriptor heap size: `256 * ARRAY_SIZE(early_resources)` CBV/SRV/UAV descriptors.
  - Dispatch: `Dispatch(16 * 1024, 256 * ARRAY_SIZE(early_resources) / (16 * 1024), 1)`.
  - Compile-time toggles: `USE_BEFORE_ALLOC` and `TEST_ALLOC_AFTER_FREE_BLOCKING`.
  - Validation pattern per element: `expected = (j % 64) | (desc_index << 8)`.
- `test_buffer_rtv_dsv_usage`:
  - Buffer resource (`DIMENSION_BUFFER`, `ROW_MAJOR`) created with:
    - no flags: expected success,
    - `ALLOW_RENDER_TARGET`: expected success (explicitly noted as surprising),
    - `ALLOW_DEPTH_STENCIL`: expected `E_INVALIDARG`.

### Dependencies
- D3D12 COM interfaces/APIs: `ID3D12Device`, `ID3D12GraphicsCommandList`, `ID3D12Fence`, descriptors, resource creation.
- VKD3D test helpers/utilities:
  - `init_compute_test_context`, `destroy_test_context`
  - `create_root_signature`, `create_compute_pipeline_state`
  - `create_default_buffer`, `create_gpu_descriptor_heap`
  - `exec_command_list`, `transition_resource_state`
  - readback helpers (`get_buffer_readback_with_command_list`, `get_readback_uint`)
- Shader include: `shaders/resource/headers/use_before_alloc_sentinel.h`.
- Optional interop: `ID3D12DXVKInteropDevice` queue lock/unlock synchronization hook.

### Integration Role
This is an aggressive conformance/regression area in the VKD3D-Proton test suite:
- Probes allocator/VA behavior under race-like conditions.
- Detects whether descriptor heap contents can be observed as swapped while GPU work is in flight.
- Captures API compatibility quirks vs native D3D12 expectations for buffer flags.

### Risks and Fragility
- Test intentionally performs “Deep UB” (descriptor updates while GPU uses heap), so outcomes can be driver-dependent and timing-sensitive.
- Known hang risk on `amdgpu`; guarded with skip logic unless Windows or NVIDIA.
- Timing-based break conditions (`fence completed`) can reduce determinism and coverage across runs/platforms.
- Heavy allocations and large descriptor counts may stress memory/driver limits in CI.

### Study Notes
- Treat `skip()` messages here as diagnostic telemetry, not just skip reasons.
- The interop queue lock/unlock is key: it forces submit visibility before late allocations, making the use-before-alloc probe meaningful.
- When triaging failures, separate:
  - hard mismatches (`ok` failures),
  - benign race signatures (zeros indicating swapped descriptor visibility),
  - platform skips/hangs.
