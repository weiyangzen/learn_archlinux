# Research: sources/gaming/vkd3d-proton/tests/d3d12_resource.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/vkd3d-proton/tests/d3d12_resource.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/vkd3d-proton/tests/d3d12_resource.c/chunk-dd1330fcb01a-00001-of-00002_research.md` |
| 2 | 262144-275275 | `Docs/researches/chunks/sources/gaming/vkd3d-proton/tests/d3d12_resource.c/chunk-dd1330fcb01a-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-dd1330fcb01a-00001-of-00002`

## `sources/gaming/vkd3d-proton/tests/d3d12_resource.c` (CHUNK `0-262144`)
### Purpose
This chunk is a large conformance/stress test suite for D3D12 resource + heap behavior in `vkd3d-proton`. It checks API-validity rules, runtime/driver edge cases, and VKD3D compatibility workarounds across committed/placed/reserved resources, mapping, copy/layout rules, and large-memory scenarios.

### Important Symbols / Configuration
- Core test entrypoints in this chunk:
  - `test_create_committed_resource()`, `test_create_heap()`, `test_create_placed_resource()`, `test_create_reserved_resource()`
  - `test_map_resource()`, `test_map_placed_resources()`, `test_map_texture_validation()`
  - `test_get_copyable_footprints()` + helper `check_copyable_footprints_()`
  - `test_resource_allocation_info()`, `test_suballocate_small_textures_size()`, `test_suballocate_small_textures()`
  - `test_read_write_subresource_2d()`, `test_read_write_subresource()` and related RT/subresource tests
  - Stress tests: suballocation, fallback RT allocation, ReBAR-like pressure, very large heaps, non-zeroed heap behavior
  - Format-heavy tests: planar video formats (`NV12/P010/P016`), large texel buffer views
  - Tight alignment test: `test_tight_resource_alignment()`
  - MSAA placed-resource workaround test: `test_placed_msaa_alignment_workaround()`
- Key patterns/macros:
  - `ok()`, `skip()`, `todo`, `todo_if`, `bug_if`, `broken()` encode expected behavior and known divergences.
  - Extensive `D3D12_RESOURCE_DESC` / `D3D12_HEAP_DESC` matrix testing.
  - Feature gates via `CheckFeatureSupport()` and helpers like `device_supports_gpu_upload_heap()`.
- Notable compatibility notes embedded in assertions:
  - Agility SDK behavior changes (e.g., relaxed state/alignment rules).
  - Vendor-specific exceptions (RADV/AMD/NVIDIA/Adreno/WARP).

### Dependencies
- Includes:
  - `d3d12_crosstest.h`
  - `vkd3d_device_vkd3d_ext.h`
- Relies on shared test framework helpers (from headers, not shown here), e.g.:
  - device/context setup (`create_device`, `init_test_context`, `init_compute_test_context`)
  - resource utilities (`create_default_buffer`, `create_readback_buffer`, `upload_texture_data*`, readback helpers)
  - shader blobs included via generated headers under `shaders/resource/headers/*.h`
  - threading/fence helpers for multithreaded stress paths

### Integration Role
- Acts as a regression net for D3D12 resource semantics implemented over Vulkan in `vkd3d-proton`.
- Encodes expected Windows/native behavior where possible, while documenting intentional VKD3D workarounds and known native/driver inconsistencies.
- High-value for preventing silent breakage in:
  - heap/resource validation
  - memory placement/alignment/suballocation
  - plane/subresource copy and mapping behavior
  - outlier large-allocation paths

### Risks / Fragility Areas
- Heavy dependence on driver/runtime quirks; expected results vary by vendor, architecture, SDK version, and feature tier.
- Many tests intentionally push undefined/edge behavior (huge buffers/heaps, over-spec texel counts, stress loops), so false positives/instability risk is nontrivial.
- Multi-threaded + fence-heavy stress tests can expose timing-sensitive flakes.
- Some tests include explicit VKD3D-specific behavior differences from native D3D12 (workaround expectations).

### Study Notes
- Treat this file as both conformance and compatibility policy documentation.
- Start by grouping tests by resource type (`committed` / `placed` / `reserved`) and then by concern (`validation`, `mapping`, `copy footprints`, `alignment`, `stress`).
- Track helper/macro semantics (`todo`, `bug_if`, `broken`) before interpreting failures.
- This chunk ends mid-file (starts `test_placed_msaa_alignments()`), so remaining cases are in the next chunk.

### Chunk 2: `chunk-dd1330fcb01a-00002-of-00002`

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
