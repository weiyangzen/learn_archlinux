## `sources/gaming/wine/dlls/d3d8/tests/visual.c` (chunk `00003/00003`)

### Purpose
This chunk contains the tail of `visual.c`, adding several focused D3D8 visual regression tests and the `START_TEST(visual)` entrypoint that executes the full suite. The tests target rasterization edge rules, managed resource behavior, shader/specular interactions, transform-lighting correctness, and generated texcoord semantics.

### Important symbols and configuration
- `test_filling_convention()`
  - Uses 8x8 viewport/render target and color-coded triangle sets (`center_tris`, `edge_tris`, nudged variants).
  - Compares per-pixel output against ASCII masks (`expected[8]` per case).
  - Exercises both shader and fixed-function vertex paths when VS 1.1 is available.
  - Lowercase mask chars (`l/t/r/b`) mark known flaky/todo cases via `todo_wine_if(...)`.
- `test_managed_reset()`
  - Verifies `D3DPOOL_MANAGED` texture survives `reset_device()` and still renders expected color.
- `test_mipmap_upload()`
  - Locks mip level 0 once, writes all mip levels contiguously, unlocks, then validates each mip via `MAXMIPLEVEL` + point mip filter.
  - Covers app behavior relying on implicit upload of all levels from level-0 lock.
- `test_specular_shaders()`
  - Tests combinations of vertex shader only, pixel shader only, and both together.
  - Checks how `D3DRS_SPECULARENABLE` and material/light state affect final color/specular contribution.
- `test_lighting_matrices()`
  - Confirms lighting responds to `VIEW` transform changes, not `WORLD` transform in the same way, and that lighting state is invalidated/recomputed appropriately.
- `test_generated_texcoords()`
  - Pixel shader outputs generated texcoords; validates `D3DTSS_TEXCOORDINDEX` modes:
    - `D3DTSS_TCI_CAMERASPACEPOSITION`
    - `D3DTSS_TCI_CAMERASPACENORMAL`
    - `D3DTSS_TCI_CAMERASPACEREFLECTIONVECTOR`
- `START_TEST(visual)`
  - Performs adapter introspection/logging, WoW64-related check, then runs all visual tests in sequence (including those above).

### Dependencies
- Direct3D8 COM interfaces and states (`IDirect3DDevice8`, shaders, FVF, render states, transforms, lights, textures, surfaces).
- Wine test infrastructure/macros: `ok`, `skip`, `trace`, `todo_wine_if`, `winetest_push_context/pop_context`.
- Shared helper utilities from this test module/common test support: `init_test_context`, `release_test_context`, `draw_textured_quad`, `check_rt_color`, `get_surface_readback`, `get_readback_color`, `color_match`, `reset_device`, `create_window`, `create_device`.

### Integration role
This is the execution tail for the D3D8 visual conformance suite. It encodes expected GPU/driver behavior that Wine/wined3d must match, and anchors regressions by asserting exact or tolerance-bound pixel results across multiple pipeline paths.

### Risks and fragility
- Pixel-exact expectations can vary by hardware/driver rasterization nuances; some cases are already marked `todo_wine_if`.
- Very small tolerance (`color_match(..., 1)`) and fixed sample coordinates can produce intermittent failures across backends.
- Shader-path coverage is capability-gated (`VertexShaderVersion >= 1.1`), so behavior differs by adapter.
- Assumptions around mip memory layout from level-0 lock are implementation-sensitive and historically app-driven.

### Study notes
- The fill-convention test is the densest: decode ASCII masks first, then map to triangle sets and nudge direction (`eps = 1/64`).
- Compare XYZRHW vs XYZ cases to understand pretransformed vs transformed rasterization expectations.
- The `specular_shaders` matrix (VS only / PS only / VS+PS) is key for understanding where specular comes from in each pipeline mode.
- `START_TEST(visual)` gives the authoritative run order and shows this chunk’s tests are part of a much larger cross-feature regression battery.
