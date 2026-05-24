## `sources/gaming/wine/dlls/d3d9/tests/visual.c` (chunk `a5167cd8425d-00004-of-00006`)

### Purpose (within this chunk)
This chunk is a dense set of **visual conformance tests** for D3D9 behavior in Wine, focused on:
- sampler defaults and unbound textures,
- `UpdateSurface` / `UpdateTexture` semantics,
- multisample + depth/stencil interactions,
- fog edge cases and interpolation,
- signed / compressed / vendor FOURCC texture formats,
- vertex pipeline semantics (`POSITION1`, blend weights, texcoord routing),
- dirty-rect propagation rules, and
- depth bias and swap-chain flip behavior.

It starts mid-test and ends mid-`test_uninitialized_varyings()`, so some setup/teardown context is outside this chunk.

### Important symbols and configuration
Key test functions defined/continued here include:
- `update_surface_test()`
- `multisample_get_rtdata_test()`
- `test_multisample_get_front_buffer_data()`
- `multisampled_depth_buffer_test()`
- `resz_test()` (uses `INTZ`/`RESZ`)
- `zenable_test()`
- `fog_special_test()`
- `volume_srgb_test()`, `volume_dxtn_test()`, `volume_v16u16_test()`
- `add_dirty_rect_test()` (+ helper `add_dirty_rect_test_draw()`)
- `test_buffer_no_dirty_update()`
- `test_per_stage_constant()`
- `test_3dc_formats()`
- `test_fog_interpolation()`, `test_negative_fixedfunction_fog()`, `test_table_fog_zw()`
- `test_position_index()`
- `test_signed_formats()`
- `test_multisample_mismatch()`
- `test_texcoordindex()`
- `test_vertex_blending()`
- `test_updatetexture()`
- `test_depthbias()`
- `test_flip()`
- start of `test_uninitialized_varyings()`

Common config patterns:
- Capability gating via `CheckDeviceFormat`, `CheckDeviceMultiSampleType`, shader version checks, texture caps.
- Heavy use of fixed-function states (`SetRenderState`, `SetTextureStageState`, `SetSamplerState`, `SetFVF`).
- Pixel verification via `getPixelColor*()` + `color_match()` with per-test tolerance.
- Known-driver divergence captured with `broken(...)` and `todo_wine(...)`.

### Dependencies
Direct dependencies:
- D3D9 COM interfaces (`IDirect3D9`, `IDirect3DDevice9`, surfaces/textures/shaders/swapchain).
- Wine test infrastructure/macros (`ok`, `skip`, `todo_wine_if`, `broken`).
- Local helpers (not defined in this chunk) such as `create_window()`, `create_device()`, `cleanup_device()`, `fill_surface()`, `getPixelColor()`, readback helpers.

### Integration role
This chunk is core to Wine’s **behavioral compatibility matrix** for D3D9. It codifies many real-driver quirks (AMD/NVIDIA/WARP differences) so regressions in `wined3d`/D3D9 translation layers are caught by pixel-level assertions and expected-error checks.

### Risks / fragility points
- High hardware/driver sensitivity; many assertions intentionally allow multiple outcomes.
- Vendor extensions (`INTZ`, `RESZ`, `ATI1`/`ATI2`) are non-portable and can produce backend-specific failure noise.
- Visual thresholds (`color_match(..., slop)`) can hide subtle regressions if too loose, or fail spuriously if too strict.
- Some tests rely on undocumented ordering hacks (e.g., dummy draw before `RESZ`) and projection-state quirks.
- Partial chunk boundaries mean some symbol assumptions may depend on code not shown here.

### Study notes
- Read each test as: **capability gate → state setup → draw/copy path → readback assertions → cleanup**.
- Track where behavior is explicitly marked “broken” vs “todo_wine”; those lines document known divergence contracts.
- The most integration-critical areas here are dirty-rect tracking, multisample/depth resolve paths, and format conversion in `UpdateTexture`/`UpdateSurface`.
