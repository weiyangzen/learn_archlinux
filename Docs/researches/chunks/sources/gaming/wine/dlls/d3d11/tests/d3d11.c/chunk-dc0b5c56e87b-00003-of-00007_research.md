## `sources/gaming/wine/dlls/d3d11/tests/d3d11.c` (chunk `00003/00007`)

### Purpose in this chunk
This segment is a dense conformance block for D3D11 behavior in Wine, focused on pipeline state, render-target/view semantics, draw instancing, resource update/copy/map rules, swapchain behavior, and UAV clears. It validates API results (`S_OK`, `E_INVALIDARG`, `E_FAIL`), output pixels, and object lifetime/refcounts against Windows behavior (including known vendor/runtime quirks).

### Important symbols and configurations
- Test entry points in this chunk:
  - `test_multiple_render_targets()`
  - `test_render_target_views()`
  - `test_layered_rendering()`
  - `test_scissor()`
  - `test_clear_state()`
  - `test_il_append_aligned()`
  - `test_instanced_draw()`
  - `test_vertex_id()`
  - `test_fragment_coords()`
  - `test_initial_texture_data()`
  - `test_update_subresource()`
  - `test_copy_subresource_region()`
  - `test_copy_subresource_region_1d()`
  - `test_copy_subresource_region_3d()`
  - `test_resource_map()`
  - `test_resource_access()`
  - `test_check_multisample_quality_levels()`
  - `test_swapchain_formats()`
  - `test_swapchain_views()`
  - `test_swapchain_flip()`
  - `test_clear_render_target_view_1d/2d/3d()`
  - `test_clear_depth_stencil_view()`
  - `test_clear_buffer_unordered_access_view()`
  - Start of `test_clear_image_unordered_access_view()`
- Helper/validation routines visible:
  - `check_resource_cpu_access_()` (map-mode legality matrix)
  - `to_sint8()`, `check_rgba_sint8_()`, `clear_uav()`
- Key configs/constants stressed:
  - Resource usages: `DEFAULT`, `IMMUTABLE`, `DYNAMIC`, `STAGING`
  - CPU access flags and map modes (`READ`, `WRITE`, `READ_WRITE`, `WRITE_DISCARD`, `WRITE_NO_OVERWRITE`)
  - RTV/SRV/UAV descriptor permutations and invalid combinations
  - Feature-level branching and runtime capability checks (`D3D_FEATURE_LEVEL_11_0`, `check_viewport_array_index_from_any_shader_support`)
  - Driver/runtime conditionals (`todo_wine`, `broken`, `is_warp_device`, `is_nvidia_device`, `damavand`, `enable_debug_layer`)

### Dependencies and external coupling
- Heavy dependency on Wine’s D3D11 test harness helpers:
  - Device/context setup: `create_device()`, `init_test_context()`, `release_test_context()`
  - Draw helpers: `draw_quad()`, `draw_color_quad()`, `draw_quad_vs()`, `draw_quad_z()`
  - Readback/check helpers: `check_texture_color()`, `check_texture_sub_resource_*()`, `get_texture_readback()`, `get_buffer_readback()`, `check_readback_data_color()`, `get_query_data()`
- Direct COM/D3D11 API usage throughout (`ID3D11Device*`, `ID3D11DeviceContext*`, descriptors, shader blobs).
- Uses precompiled shader bytecode arrays embedded inline for deterministic behavior.

### Integration role in repo/test suite
- Acts as behavioral contract coverage for Wine’s D3D11 implementation and its wined3d/backend interactions.
- Verifies both core correctness and edge semantics:
  - State initialization and `ClearState()` reset guarantees.
  - View creation validation and format compatibility.
  - Subresource indexing/mip/array/depth routing.
  - Copy/update semantics with degenerate boxes and partial regions.
  - Shader semantic plumbing (`SV_VertexID`, `SV_InstanceID`, layered rendering indices).
  - Swapchain format acceptance and flip/sequential buffer behavior.
- Also documents known compatibility gaps with `todo_wine` markers, serving as a roadmap for implementation parity.

### Risks and fragility points
- High sensitivity to backend/vendor differences:
  - Several assertions explicitly allow alternate/broken outcomes.
  - WARP and some vendor drivers have known divergent behavior.
- Debug-layer-dependent expectations (null-arg validation and state query behavior can differ).
- Color checks rely on exact packed values with tight tolerances; conversions (UNORM/SRGB/SINT/float packing) are easy regression points.
- Very broad API surface in one file means refactors can create cascading failures if helper behavior changes.

### Study notes
- `test_clear_state()` is a central reference for expected default pipeline state and full-state reset behavior.
- `test_render_target_views()` and `invalid_desc_tests[]` provide a practical matrix for RTV legality rules.
- `test_update_subresource()` and `test_copy_subresource_region*()` are valuable for understanding box semantics, pitch/slice handling, and no-op edge cases.
- `test_clear_buffer_unordered_access_view()` is a good guide for typed/raw/structured UAV clear encoding expectations.
- Chunk ends mid-definition of `test_clear_image_unordered_access_view()`; full image-UAV matrix interpretation requires the next chunk.
