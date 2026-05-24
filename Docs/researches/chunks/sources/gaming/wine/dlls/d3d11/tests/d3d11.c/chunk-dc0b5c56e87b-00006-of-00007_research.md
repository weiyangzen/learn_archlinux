## CHUNK: `sources/gaming/wine/dlls/d3d11/tests/d3d11.c` (bytes 1310720–1572864)

### Purpose
This chunk is a dense conformance/regression test block for D3D11 behavior in Wine, focusing on rasterization, depth/stencil rules, format compatibility, MSAA/sample semantics, blending, resource hazards, and deferred-context semantics. It validates results via readback against expected values and known vendor quirks.

### Important symbols / configuration
- Helper: `clamp_depth_bias()` used by `test_depth_bias()`.
- Major tests in this chunk:
  - Viewport/depth: `test_fractional_viewports()`, `test_negative_viewports()`, `test_depth_bias()`, `test_depth_clip()`, `test_multiple_viewports()`.
  - Depth/stencil + shader semantics: `test_early_depth_stencil()`, `test_conservative_depth_output()`, `test_clip_distance()`, `test_combined_clip_and_cull_distances()`.
  - Format/resource copy compatibility: `test_format_compatibility()`, `test_compressed_format_compatibility()`, `test_generate_mips()`, `test_render_a8()`, `test_texture_compressed_3d()` (starts here, truncated).
  - MSAA/sample behavior: `test_alpha_to_coverage()`, `test_unbound_multisample_texture()`, `test_multisample_resolve()`, `test_sample_shading()`, `test_sample_mask()`, `test_standard_pattern()`.
  - OM/blend rules: `test_color_mask()`, `test_independent_blend()`, `test_dual_source_blend()`, `test_sample_attached_rtv()`.
  - Deferred context correctness: `test_deferred_context_state()`, `test_deferred_context_swap_state()`, `test_deferred_context_rendering()`, `test_deferred_context_queries()`, `test_deferred_context_map()`.
- Extensive embedded shader bytecode arrays (`DWORD[]`) define precise shader behavior without runtime compilation.
- Uses tolerance-based verification (`compare_*`, `todo_wine_if`, `broken`, vendor gates like `is_amd_device`, `is_warp_device`, `damavand`).

### Dependencies
- D3D11/DXGI COM APIs and descriptors (`ID3D11*`, `DXGI_FORMAT`, `D3D11_*_DESC`).
- Wine test harness helpers (`ok`, `skip`, `winetest_push_context`, readback/check utilities, context setup helpers like `init_test_context*`, `draw_quad*`, `create_buffer`).

### Integration role
- Acts as a high-signal compatibility contract for Wine’s D3D11 stack and backend implementations (including hardware/driver-specific deviations).
- Guards correctness of state transitions, copy rules, binding hazards, and deferred command list semantics that many games rely on.

### Risks / fragility
- Hardware/vendor divergence is explicit; many tests are conditional/todo, so backend or driver changes can flip expectations.
- Hardcoded numeric expectations and tolerances can become brittle across precision/path changes.
- Monolithic test concentration increases maintenance cost and makes failures noisy without context filtering.

### Study notes
- Useful pattern: each test isolates one API rule, sets minimal pipeline state, performs draw/copy, then validates memory-level output.
- Deferred-context tests are especially valuable for understanding command-list save/restore semantics and map/update edge cases.
- `test_sample_attached_rtv()` is a key reference for SRV/RTV (and DSV read-only flag) hazard/unbinding behavior.
