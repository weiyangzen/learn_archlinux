# Research: sources/gaming/wine/dlls/d3d10core/tests/d3d10core.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/d3d10core/tests/d3d10core.c`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/d3d10core/tests/d3d10core.c/chunk-429967be995f-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/dlls/d3d10core/tests/d3d10core.c/chunk-429967be995f-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/gaming/wine/dlls/d3d10core/tests/d3d10core.c/chunk-429967be995f-00003-of-00004_research.md` |
| 4 | 786432-876275 | `Docs/researches/chunks/sources/gaming/wine/dlls/d3d10core/tests/d3d10core.c/chunk-429967be995f-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-429967be995f-00001-of-00004`

## `sources/gaming/wine/dlls/d3d10core/tests/d3d10core.c` (chunk 1/4)

### Purpose
This chunk builds the core test harness for Wine’s `d3d10core` conformance tests and implements a large set of API-behavior tests around resource/view creation, shader/state object creation, query behavior, and pipeline state semantics. It heavily validates D3D10 vs D3D11 interop (`QueryInterface`, descriptor translation, shared object identity, refcount behavior).

### Important Symbols / Configuration
- Global runtime toggles: `damavand`, `use_adapter_idx`, `enable_debug_layer`, `use_warp_adapter`, `use_mt`.
- Test scheduler: `queue_test()`, `run_queued_tests()`, `thread_func()` for optional multithreaded execution.
- Descriptor helpers/checkers:
  - `get_srv_desc()` / `check_srv_desc_()`
  - `get_rtv_desc()` / `check_rtv_desc_()`
  - `get_dsv_desc()` / `check_dsv_desc_()`
- Readback utilities:
  - `struct resource_readback`, `get_*_readback()`, `release_resource_readback()`
  - `check_readback_data_*()` and texture-wide validators.
- Device/swapchain/context setup:
  - `create_adapter()`, `create_device()`, `create_swapchain()`
  - `init_test_context_()` / `release_test_context_()`
- Draw helpers:
  - `draw_quad_vs_()`, `draw_quad_z_()`, `draw_color_quad_()`
  - Embedded DXBC shader blobs (VS/PS/GS) used for deterministic tests.
- Large test entry points (partial set in this chunk):
  - `test_feature_level`, `test_device_interfaces`
  - `test_create_texture{1d,2d,3d}`, `test_*_interfaces`
  - `test_create_*_view` (DSV/RTV/SRV) and descriptor validation matrices
  - `test_create_shader`, `test_create_*_state`, `test_create_query`
  - Query behavior tests (`occlusion`, `pipeline_statistics`, `timestamp`, `so_statistics`)
  - Raster/scissor and clear-state coverage (`test_scissor`, partial `test_clear_state`).

### Dependencies
- Headers/APIs: `d3d11_4.h`, DXGI/D3D10 COM APIs, Win32 threading/windowing, Wine test framework (`wine/test.h`), Wine platform hooks (`winetest_platform`, `todo_wine`, `broken`, `win_skip`).
- Implicit dependency on runtime GPU/driver behavior, including WARP/REF fallback and vendor-specific quirks.

### Integration Role
- Acts as a compatibility contract test layer between Wine `d3d10core` and expected Windows behavior.
- Verifies object model integrity (interface availability, refcount ownership, device linkage).
- Validates default descriptor inference and invalid-argument rejection across many resource/view permutations.
- Confirms D3D10 objects’ D3D11 identity/descriptor mapping where supported.

### Risks / Fragility
- Hardware/vendor variance is significant; many tests include `broken()`/`todo_wine_if()` and WARP exceptions.
- DXBC blobs are opaque and hard to maintain/review.
- Strict refcount assertions can become brittle if internal ownership changes.
- `compare_float()` uses bit reinterpret casts (`*(int *)&f`), which may rely on compiler behavior.
- This chunk ends mid-`test_clear_state`; final assertions/reset logic are not visible here.

### Study Notes
- The file uses a strong pattern: data-table-driven descriptor cases + explicit expected normalized descriptors.
- Readback helpers are reusable for future render/output validation tests.
- Interop checks consistently test both directions (D3D10 object queried as D3D11, and reverse creation identity where possible).
- For future modifications, mirror the existing style: explicit `E_INVALIDARG` tests, refcount checks, and per-driver exception annotations.

### Chunk 2: `chunk-429967be995f-00002-of-00004`

## Chunk Notes: `sources/gaming/wine/dlls/d3d10core/tests/d3d10core.c` (bytes 262144–524288)

### Purpose
This chunk is a large mid-file segment of the D3D10 core conformance tests. It validates runtime behavior for:
- pipeline state reset / retrieval (`ClearState`, getters, object lifetime),
- blending correctness,
- texture sampling semantics (1D/2D/array/cube, typed/typeless, compressed, sRGB, integer formats),
- depth/stencil sampling and comparison sampling,
- MRT and instancing behavior,
- resource update/copy APIs (`UpdateSubresource`, `CopySubresourceRegion`),
- CPU access + mapping rules for buffers/textures across usage/bind combinations,
- swapchain format/view/flip behavior,
- clear operations and default depth state behavior.

### Important symbols and configuration
- Test entry points: `test_blend`, `test_texture1d`, `test_texture`, `test_cube_maps`, `test_depth_stencil_sampling`, `test_sample_c_lz`, `test_multiple_render_targets`, `test_private_data`, `test_state_refcounting`, `test_il_append_aligned`, `test_instanced_draw`, `test_fragment_coords`, `test_initial_texture_data`, `test_update_subresource`, `test_copy_subresource_region`, `test_copy_subresource_region_1d`, `test_resource_access`, `test_check_multisample_quality_levels`, `test_cb_relative_addressing`, `test_vs_input_relative_addressing`, `test_swapchain_formats`, `test_swapchain_views`, `test_swapchain_flip`, `test_clear_render_target_view_1d`, `test_clear_render_target_view_2d`, `test_clear_depth_stencil_view`, `test_initial_depth_stencil_state`, and start of `test_draw_depth_only`.
- Heavy data-driven tables:
  - `texture_tests[]` / `srv_tests[]` define expected behavior across formats, mips, filters, LOD controls.
  - many expected color tables (`*_colors`) encode canonical output.
- Shader programs are embedded as precompiled DWORD blobs (`vs_code`, `ps_code`) with commented HLSL for intent.
- Common constants/macros used as behavioral contracts:
  - `D3D10_DEFAULT_SAMPLE_MASK`,
  - `D3D10_VIEWPORT_AND_SCISSORRECT_OBJECT_COUNT_PER_PIPELINE`,
  - slot count macros for CB/SRV/samplers/SO/MRT,
  - `D3D10_FLOAT32_MAX`,
  - `D3D10_APPEND_ALIGNED_ELEMENT`.
- Tolerance-aware checks: `compare_color(..., tolerance)`, `check_texture_float(..., tolerance)`.

### Dependencies and helpers used
Relies on local test utilities from this file/test suite (not defined in chunk), e.g.:
- setup/teardown: `init_test_context`, `release_test_context`, `create_device`, `create_swapchain`,
- drawing helpers: `draw_quad`, `draw_quad_vs`, `draw_color_quad`, `set_viewport`,
- verification/readback: `get_texture_color`, `get_texture_readback`, `get_readback_color`, `check_texture_color`, `check_texture_float`, `check_texture_vec4`, `check_texture_sub_resource_*`,
- format helpers: `get_srv_desc`, `set_box`,
- platform probes: `is_warp_device`, `is_d3d11_interface_available`, `is_amd_device`, `is_nvidia_device`,
- Wine test macros: `ok`, `todo_wine`, `todo_wine_if`, `skip`, `win_skip`, `broken`.

### Integration role
This chunk is core behavioral coverage for `d3d10core` compatibility in Wine:
- protects API contracts expected by native D3D10 apps,
- captures cross-driver quirks while preserving expected baseline semantics,
- verifies interop edges (DXGI private data, D3D10/D3D11 interface overlap, typeless SRV reinterpretation),
- ensures state/object lifetime semantics and resource access rules remain stable during implementation changes.

### Risks / fragile areas
- High hardware/driver variability: multiple `todo_wine`, `broken(...)`, vendor/device skips.
- WARP and legacy Windows behavior divergence explicitly acknowledged.
- Integer/typed SRV and typeless reinterpretation are easy regression points.
- Boundary-box update/copy tests rely on exact API validation behavior (NULL/invalid boxes, zero extents).
- Embedded shader bytecode is hard to maintain manually; mismatch between comments and blobs is a latent risk.
- Refcount tests are strict and can fail with subtle ownership bugs in state binding/caching.
- Swapchain flip tests depend on specific present/buffer-rotation semantics and may be timing-sensitive.

### Study notes
- Read this chunk as a set of spec assertions, not rendering demos.
- Start with table-driven tests (`texture_tests`, `srv_tests`) to understand coverage surface.
- Use HLSL comments above each shader blob to interpret expected IO/operations quickly.
- Pay attention to “null resource” test cases: they encode required zero-return behavior.
- Distinguish `Load` vs `Sample`/`SampleBias`/`SampleLevel` paths; LOD handling differs and is explicitly tested.
- The CPU-access matrix in `test_resource_access` is a compact map of legal `Usage × BindFlags × CPUAccessFlags`.
- Swapchain/private-data tests serve as interop contract checks beyond pure rendering correctness.

### Chunk 3: `chunk-429967be995f-00003-of-00004`

## `sources/gaming/wine/dlls/d3d10core/tests/d3d10core.c` (chunk 3/4)

### Purpose in this chunk
This segment is a dense conformance/regression block for Wine’s D3D10 path. It exercises shader model 4 behavior, input assembler format conversion/alignment, stream output rules, resource/view binding edge cases, depth/stencil/rasterization semantics, format support/compatibility, mip generation, and clip/cull distance behavior.

### Important symbols and configuration
- Core harness/helpers used repeatedly:
  - `init_test_context()`, `release_test_context()`, `create_device()`
  - draw helpers: `draw_quad()`, `draw_color_quad()`, `draw_color_quad_vs()`, `draw_quad_z()`
  - validation helpers: `check_texture_color()`, `check_texture_vec4()`, `check_texture_uvec4()`, `check_texture_float()`, `get_texture_readback()`
- Test-control macros:
  - `ok()`, `skip()`, `win_skip()`, `todo_wine_if()`, `todo_wine`
  - feature/driver gates like `damavand`, `is_warp_device()`, `enable_debug_layer`
- Heavy use of embedded DXBC blobs (`DWORD ..._code[]`) with `#if 0` HLSL comments as intended shader source.
- Many tests assume 640x480 style viewport/backbuffer behavior and compare exact/near-exact packed colors.

### Key test groups present here
- Shader IO/interface:
  - `test_shader_stage_input_output_matching()`
  - `test_shader_interstage_interface()`
- SM4 control-flow/ops:
  - `test_sm4_if_instruction()`, `test_sm4_breakc_instruction()`, `test_sm4_continuec_instruction()`
  - `test_sm4_discard_instruction()`, `test_sm4_ret_instruction()`
- IA/input layout semantics:
  - `test_create_input_layout()`, `test_input_layout_alignment()`, `test_input_assembler()`
  - `test_index_buffer_offset()`, `test_primitive_restart()`
- Resource/sampler/shader resource behavior:
  - `test_null_sampler()`, `test_unbind_shader_resource_view()`, `test_buffer_srv()`
  - `test_shader_input_registers_limits()`, `test_resinfo_instruction()`, `test_generate_mips()`
- Numeric/special value behavior:
  - `test_immediate_constant_buffer()`, `test_fp_specials()`, `test_uint_shader_instructions()`, `test_ddy()`
- Raster/depth/stencil/culling/blending:
  - `test_face_culling()`, `test_stencil_separate()`, `test_depth_bias()`
  - `test_line_antialiasing_blending()`, `test_alpha_to_coverage()` (chunk ends mid-function)
- Format capability/compatibility:
  - `test_format_support()`, `test_format_compatibility()`, `test_compressed_format_compatibility()`
- Geometry/stream-output:
  - `test_geometry_shader()`, `test_stream_output()`, `test_stream_output_resume()`, `test_stream_output_vs()`
- Clip/cull distances:
  - `test_clip_distance()`, `test_combined_clip_and_cull_distances()`

### Dependencies and integration role
- Depends on D3D10/DXGI COM interfaces and Wine test framework (`ok`, `skip`, context macros).
- Integrates as behavioral contract tests for `d3d10core` + underlying `wined3d` translation path.
- Uses cross-driver/feature-condition handling to keep suite usable across native/WARP/vendor variance while still flagging Wine-specific gaps.

### Risks / fragile points
- Many assertions are pixel-exact or tight-tolerance and can be sensitive to backend precision, format packing, or driver quirks.
- Several `todo_wine*` markers indicate known deviations; these can hide regressions if not revisited.
- Embedded bytecode blobs are hard to audit/maintain; source intent is in comments but not executable.
- Chunk starts/ends mid-function, so setup/teardown continuity for first/last shown tests is partial in this view.

### Study notes
- Best way to understand intent quickly: read each function’s `#if 0` HLSL block first, then map to expected colors/data checks.
- For debugging failures, classify by pipeline stage (IA, VS/GS/PS, OM/RS, resource/view) because tests are stage-isolated by design.
- `test_stream_output*`, `test_depth_bias()`, and format compatibility tests are especially high-value for backend correctness due to breadth and edge-case coverage.

### Chunk 4: `chunk-429967be995f-00004-of-00004`

### CHUNK: `sources/gaming/wine/dlls/d3d10core/tests/d3d10core.c` (tail, bytes 786432-876275)

**Purpose**
- This tail section is a dense conformance/regression suite for D3D10 pipeline edge cases, mostly around render-target behavior, multisampling, blending, depth/stencil semantics, vertex/input formats, and backend-specific regressions.
- It also contains the test entrypoint (`START_TEST`) that configures runtime mode and queues nearly all tests in the file.

**Important symbols and configuration**
- Test functions in this chunk:
  - `test_unbound_multisample_texture`, `test_multiple_viewports`, `test_multisample_resolve`, `test_sample_mask`, `test_depth_clip`, `test_staging_buffers`, `test_render_a8`, `test_desktop_window`, `test_color_mask`, `test_independent_blend`, `test_dual_source_blend`, `test_unbound_streams`, `test_texture_compressed_3d`, `test_dynamic_map_synchronization`, `test_rtv_depth_slice`, `test_stencil_only_write_after_clear`, `test_vertex_formats`, `test_layered_rtv_mismatch`, `test_clear_after_draw`.
- Global/runtime toggles used here:
  - `damavand` (detected Vulkan renderer path via `wined3d_get_renderer()`).
  - `enable_debug_layer` (`--validate`), `use_warp_adapter` (`--warp`), `use_adapter_idx` (`--adapter N`), `use_mt` (`--single` and env `WINETEST_NO_MT_D3D`).
- Backend/driver expectation controls:
  - `todo_wine_if(...)`, `broken(...)`, vendor checks like `is_amd_device(device)`.

**Dependencies**
- Heavy use of D3D10/DXGI COM APIs (`ID3D10Device_*`, swapchain/factory/device interfaces).
- Winetest harness helpers/macros (`ok`, `skip`, `winetest_push_context`, `queue_test`, `run_queued_tests`).
- Local test utility layer (`init_test_context`, `draw_quad`, `draw_color_quad`, `get_texture_readback`, `check_texture_*`, `create_buffer`, etc.).
- Embedded precompiled shader bytecode arrays (`DWORD ..._code[]`) for VS/PS/GS behavior control.

**Integration role**
- Acts as the final validation block for nuanced GPU state interactions and known game-triggered regressions (explicitly mentions SnowRunner, Sonic Colors: Ultimate, My Place).
- `START_TEST(d3d10core)` is the orchestration hub:
  - Detects renderer/backend.
  - Parses CLI knobs.
  - Queues broad parallelizable test set.
  - Runs a few historically flaky tests serially afterward (`test_stream_output_vs`, `test_instanced_draw`, `test_generate_mips`).

**Risks / fragile areas**
- Platform/driver variance is high:
  - Some paths are guarded as broken on specific AMD hardware.
  - Debug layer changes behavior (e.g., viewport count query path).
  - Vulkan-specific regressions are tracked via `damavand` conditions.
- Multithreading instability:
  - Explicit 32-bit Wine safeguard disables MT due to VA pressure/chunk allocator behavior.
  - Some tests are intentionally not parallel due to random fail/crash history.
- Precision/tolerance sensitivity:
  - Many checks rely on exact/near-exact color/float decode expectations (compressed formats, blending, resolve, format reinterpretation), prone to backend quantization differences.

**Study notes**
- This chunk is best read as themed groups:
  1. Raster/viewport/scissor/depth state semantics.
  2. MSAA resolve/sample-mask behavior across typed/typeless/sRGB combinations.
  3. MRT blend/write-mask/dual-source behavior.
  4. Format decode correctness (vertex formats, BC4 3D sampling, A8 render target).
  5. Regression-specific invalidation/layering/clear-order tests.
- The `START_TEST` queue list is effectively the file’s functional index and execution contract.
