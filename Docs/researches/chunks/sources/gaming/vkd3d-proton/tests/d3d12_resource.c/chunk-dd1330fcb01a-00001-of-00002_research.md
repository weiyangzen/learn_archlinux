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
