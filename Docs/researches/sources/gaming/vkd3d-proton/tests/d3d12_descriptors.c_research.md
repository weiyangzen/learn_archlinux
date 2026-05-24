# Research: sources/gaming/vkd3d-proton/tests/d3d12_descriptors.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/vkd3d-proton/tests/d3d12_descriptors.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/vkd3d-proton/tests/d3d12_descriptors.c/chunk-02f729664f46-00001-of-00002_research.md` |
| 2 | 262144-323784 | `Docs/researches/chunks/sources/gaming/vkd3d-proton/tests/d3d12_descriptors.c/chunk-02f729664f46-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-02f729664f46-00001-of-00002`

## `sources/gaming/vkd3d-proton/tests/d3d12_descriptors.c` (CHUNK 1/2)

### Purpose
Conformance/regression test suite for D3D12 descriptor behavior in vkd3d-proton: descriptor heap creation, descriptor table/root descriptor updates, descriptor copies, null descriptors, typed format casting, sampler behavior, and robustness/undefined-edge cases.

### Important symbols and configuration
- Test entry functions are `test_*` routines (e.g., `test_create_descriptor_heap`, `test_copy_descriptors`, `test_null_srv`, `test_typed_srv_uav_cast`, `test_uav_3d_sliced_view`).
- Heavy use of shared harness from `d3d12_crosstest.h`:
  - context setup/teardown: `init_test_context`, `init_compute_test_context`, `destroy_test_context`
  - resource helpers: `create_default_texture/buffer`, `upload_*`, `transition_*`
  - validation: `check_sub_resource_uint`, `get_*_readback`, `ok`, `skip`, `todo`
- Shader bytecode is mostly included from generated headers under `shaders/descriptors/headers/*.h`; one inline DXBC blob appears in `test_descriptor_tables`.
- Feature-gated paths:
  - DXIL support checks (`context_supports_dxil`)
  - options checks (`D3D12_FEATURE_D3D12_OPTIONS3/17/19`, shader model 6.6, root sig 1.2, device11)
- Descriptor API coverage:
  - `Create*View`, `CopyDescriptors`, `CopyDescriptorsSimple`
  - root descriptor tables vs root CBV/SRV/UAV descriptors
  - sampler/static sampler variants including `CreateSampler2`.

### Dependencies
- Direct3D12 interfaces and DXGI format semantics.
- vkd3d-proton cross-test infrastructure and shader header artifacts.
- Vendor/driver behavior assumptions are explicitly handled (AMD/NV/Intel/RADV/ANV branches, skips, TODOs).

### Integration role
This file is a high-value behavior contract for descriptor translation from D3D12 to Vulkan in vkd3d-proton. It validates correctness, robustness, and compatibility quirks that impact real game workloads, including descriptor aliasing, null descriptors, typed/raw view interactions, and large descriptor heaps.

### Risks and fragility points
- Intentionally undefined/exploratory scenarios can trigger device loss or hangs; many tests include guard skips.
- Driver-specific divergence is expected; several checks are `todo` or accept multiple outputs.
- Stress tests allocate very large heaps/resources (e.g., 1,000,000 descriptors) and can be memory-intensive.
- Some comments document native-runtime inconsistencies; passing behavior may be “compatibility” rather than strict spec purity.

### Study notes
- Treat this as behavior documentation, not just pass/fail tests; inline comments encode important real-world assumptions.
- For debugging failures, correlate by test function theme: heap lifecycle, table update timing, copy semantics, null behavior, typed cast rules, sampler edge behavior.
- This chunk ends mid-function (`test_sampler_rounding`); complete interpretation requires chunk 2/2.

### Chunk 2: `chunk-02f729664f46-00002-of-00002`

## File: `sources/gaming/vkd3d-proton/tests/d3d12_descriptors.c` (chunk `...00002-of-00002`)

### Purpose
This chunk is the back half of descriptor-focused D3D12 conformance/regression tests. It stress-tests sampler addressing/rounding, SRV/UAV reinterpretation rules, custom border-color behavior (including sRGB/swizzle quirks), very large buffer descriptors, static sampler dynamic indexing, and intentionally broken descriptor table VAs.

### Important symbols and configuration
- `test_tex_array_reinterpretation(use_dxil, dim, uav)` + wrappers (`test_tex2d_array_reinterpretation_*`, `test_rwtex1d_array_reinterpretation_*`)
  - Builds 1D/2D texture resources with 16 layers × 8 mips.
  - Creates many SRV/UAV views (including null descriptors) with varying `ViewDimension`, mip/layer windows.
  - Verifies `GetDimensions`, mip/layer visibility, and sampled value mapping per descriptor window.
- Sampling rounding block (continuation from earlier function)
  - Validates expected ranges for gather/point/linear sampling using fixed-point rounding assumptions and vendor/runtime exceptions (`opts19.PointSamplingAddressesNeverRoundUp`, NVIDIA/WARP/AMD/Intel branches).
- `test_custom_border_color_limits()`
  - Allocates 4 sampler heaps × 2048 samplers each; unique-ish custom border colors with overlap to test de-duplication/palette pressure.
  - Checks vendor-specific overflow behavior (`todo_if` / special AMD Windows handling).
- `decode_srgb()`, `encode_srgb()`, `test_custom_border_color_srgb()`
  - Tests border-color + SRV swizzle interactions across UNORM vs UNORM_SRGB descriptors.
  - Accepts either “spec-like swizzle” or observed NVIDIA alternative behavior.
- `test_large_buffer_descriptors()`
  - Uses sparse/reserved 4 GB buffer + tile mappings.
  - Creates near-runtime-limit SRVs (structured stride 4/2 and RAW) and validates reads around high offsets.
- `test_static_sampler_dynamic_index()`
  - Root signature with static samplers in `RegisterSpace = 100`.
  - Confirms fixed-size sampler array PSO creation rejection, but unsized dynamic indexing path compiles/runs.
- `test_descriptor_heap_broken_table_va()`
  - Deliberately passes out-of-bounds/garbled descriptor-table GPU VAs to probe robustness and app-compat behavior.

### Dependencies
- D3D12 interfaces and descriptors (`ID3D12Device`, command list APIs, root signatures, SRV/UAV/sampler descriptors).
- Test harness helpers: context init/destroy, resource creation/upload, transitions, readback (`get_buffer_readback_with_command_list`, `get_readback_*`, `ok`, `todo_if`, `bug_if`, vendor predicates).
- Embedded shader blobs via headers in `shaders/descriptors/headers/*.h` (DXBC/DXIL variants).

### Integration role
- Acts as cross-vendor behavior lock for vkd3d-proton descriptor emulation and translation edge cases.
- Encodes real-world compatibility expectations where strict spec behavior diverges from shipped drivers/runtime.
- Provides guardrails for regressions in descriptor indexing, sampler handling, sparse-buffer SRV addressing, and null/broken descriptor tolerance.

### Risks
- Several tests intentionally exercise undefined or dangerous behavior; comments note potential GPU hangs (especially AMD Windows).
- Expected-value logic is heavily vendor-conditional; driver updates may flip outcomes and require test expectation maintenance.
- Precision tolerances (ULP/sRGB epsilon) are fragile across implementations and shader compiler paths (DXBC vs DXIL).

### Study notes
- Track where tests assert strict correctness vs “accept one of multiple vendor behaviors.”
- Pay attention to `bug_if`/`todo_if` markers: they encode known platform debt, not necessarily regressions.
- The broken-VA and huge-SRV tests are particularly important for robustness/app-compat policy decisions in translation layers.
