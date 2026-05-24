## `sources/gaming/wine/dlls/d3d9/tests/visual.c` (chunk `1048576-1310720`)

### Purpose
This chunk is a dense conformance/regression block for Wine’s D3D9 visual behavior. It validates rendering correctness by drawing controlled geometry/shaders, reading back pixels, and comparing expected colors across many API/state combinations.

### Important symbols and configuration
- Test entry points in this chunk include:
  - `test_multisample_init`, `test_depth_stencil_init`, `test_texture_blending`, `test_color_clamping`
  - `test_line_antialiasing_blending`, `test_dsy`, `test_evict_bound_resources`, `test_max_index16`
  - `test_backbuffer_resize`, `test_drawindexedprimitiveup`, `test_vertex_texture`
  - `test_mvp_software_vertex_shaders`, `test_null_format`, `test_map_synchronisation`
  - `test_color_vertex`, `test_sysmem_draw`, `test_nrm_instruction`
  - `test_desktop_window`, `test_mismatched_sample_types`, `test_draw_mapped_buffer`
  - `test_sample_attached_rendertarget`, `test_alpha_to_coverage`, `test_sample_mask`
  - `test_dynamic_map_synchronization`, `test_filling_convention`
  - `test_managed_reset`, `test_managed_generate_mipmap`, `test_mipmap_upload`
  - `test_default_diffuse`, `test_default_attribute_components`, `test_format_conversion`
  - `test_ffp_w`, `test_fog`, and start of `test_texture_transform_flags`.
- Repeated capability gates:
  - Shader model checks (`D3DVS_VERSION`, `D3DPS_VERSION`)
  - format/caps checks (`CheckDeviceFormat`, `CheckDeviceFormatConversion`, `TextureOpCaps`, multisample support)
  - adapter/vendor branching (`adapter_is_warp`, `adapter_is_amd`, NVIDIA-specific FOURCC paths like `ATOC`, `A2M1`).
- Validation pattern:
  - `Clear` → draw (`DrawPrimitive*` / `DrawIndexedPrimitive*`) → readback (`getPixelColor` / `get_rt_readback`) → `ok(color_match(...))`.
  - Frequent `todo_wine` / `broken(...)` annotations encode known native/WARP/vendor deviations.

### Dependencies
- Internal helpers from other parts of the test suite:
  - setup/teardown: `create_window`, `create_device`, `init_test_context`, `reset_device`, `release_test_context`, `cleanup_device`
  - readback/assert: `getPixelColor`, `get_rt_readback`, `get_readback_color`, `check_rt_color`, `check_expected_rt_color`, `color_match`
  - adapter detection/utilities: `adapter_is_warp`, `adapter_is_amd`, `device_is_d3d10`, `wait_query`, `fill_surface`, `fill_texture`, `draw_textured_quad`.
- External API surface: heavy D3D9 COM usage (`IDirect3D9*`, `IDirect3DDevice9*`, textures, RT/DS surfaces, shaders, queries, vertex declarations/buffers).

### Integration role
- This section acts as high-signal behavioral coverage for `wined3d`/`d3d9` translation paths: fixed-function emulation, shader semantics, resource lifetime, mapping synchronization, RT/DS interactions, multisampling/ATOC/sample mask, and format conversion.
- It documents expected Windows behavior and tolerated vendor quirks, helping prevent regressions while keeping compatibility with real-world game edge-cases (explicit game references appear in comments).

### Risks and fragility points
- High hardware/driver variability: many tests rely on exact pixel outcomes and timing-sensitive behavior.
- Performance-counter–based synchronization tests (`test_map_synchronisation`) can be noisy across environments.
- Vendor-specific branches/FOURCC controls (`ATOC`, `A2M1`) are inherently brittle and may change with drivers.
- Several tests intentionally depend on undefined/edge behavior (mismatched sampler/texture dimensionality, sampling attached RTs), so failures need careful triage vs true regressions.

### Study notes
- Treat this chunk as a behavior spec library for D3D9 corner cases, not just unit tests.
- The most reusable diagnostic motifs are:
  - capability-gated test tables,
  - deterministic fullscreen quad draws,
  - explicit known-broken paths (`broken`, `todo_wine_if`),
  - resource lifetime/refcount assertions after each scenario.
- `test_texture_blending`, `test_nrm_instruction`, `test_fog`, and `test_filling_convention` are especially useful for understanding fixed-function + shader interaction rules and rasterization conventions.
