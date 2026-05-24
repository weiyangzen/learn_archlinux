## Chunk Notes: `sources/gaming/wine/dlls/d3d8/tests/visual.c` (chunk 1/3)

### Purpose
This chunk is the core of Wine’s D3D8 visual conformance tests: it renders targeted scenes, reads back pixels/surfaces, and checks exact or tolerance-based colors to match Windows driver/runtime behavior (including known quirks).

### Important symbols and configuration
- `struct d3d8_test_context`, `init_test_context()`, `release_test_context_()`, `create_device()`: reusable harness for window + D3D8 device/backbuffer lifecycle.
- Readback helpers: `get_surface_readback()`, `get_readback_color()`, `release_surface_readback()`, `getPixelColor()`, `check_rt_color_()`.
- Comparison helpers: `compare_uint()`, `color_match()`, `compare_float()` (ULP-based), `compare_vec4()`.
- Platform/driver conditionals: `is_win64`, `new_wow64`, `adapter_is_warp()`, plus many `todo_wine_if()` / `broken()` expectations.
- Fixed test defaults used repeatedly: `640x480`, `D3DFMT_A8R8G8B8` backbuffer, `D3DFMT_D24S8` depth-stencil, `D3DSWAPEFFECT_DISCARD`.

### Major test coverage in this chunk
- Baseline render/present correctness: `test_sanity()`.
- Fixed-function lighting behavior and matrix edge cases: `lighting_test()`, `test_specular_lighting()`.
- `Clear()` rectangle semantics and invalid/ignored rect patterns: `clear_test()`.
- Fog behavior across vertex/table fog, transformed/untransformed vertices, and shader interaction: `fog_test()`, `fog_with_shader_test()`, `fog_special_test()`.
- Pixel shader opcode semantics (notably `cnd`, coissue behavior, ps_1.1–1.4 differences): `cnd_test()`.
- Z-range clipping/depth behavior with FVF and shader paths: `z_range_test()`, `depth_clamp_test()`, `zenable_test()`.
- Scalar VS instruction behavior (`rcp`, `rsq`, `exp/expp`, `log/logp`): `test_scalar_instructions()`.
- Offscreen RT and blending behavior with/without alpha channels: `offscreen_test()`, `test_blend()`.
- Palette textures (`D3DFMT_P8`) and alpha-palette capability handling: `p8_texture_test()`.
- Texture stage operation correctness matrix (`D3DTOP_*`): `texop_test()`.
- Depth-stencil sharing/copy behavior across RT switches and partial-copy effects: `depth_buffer_test()`, `depth_buffer2_test()`.
- Vendor extension paths for depth-as-texture and resolves: `intz_test()`, `shadow_test()`, `resz_test()`.
- Volume texture format sampling checks (`DXT1/3/5`, `V16U16`): `volume_dxtn_test()`, `volume_v16u16_test()`.
- Managed/system/default dirty-rect propagation semantics: `add_dirty_rect_test()` (truncated in this chunk).

### Dependencies and integration role
- Depends on Win32 + D3D8 COM APIs (`d3d8.h`) and Wine test framework (`wine/test.h` macros `ok`, `skip`, `trace`, `broken`, `todo_wine_if`).
- Acts as a high-value regression oracle for Wine’s D3D8 implementation, especially behavior parity vs native Windows and historical GPU/driver quirks.
- Cross-validates fixed-function pipeline, shader model 1.x behavior, resource management, and extension compatibility in one suite.

### Risks and maintenance concerns
- High hardware/driver variability; many expectations are intentionally tolerant or marked broken/todo.
- Some tests encode historical behavior comments (“Win10 20H?”, old Nvidia/ATI quirks), so outcomes can drift with runtime changes.
- `compare_float()` uses bit reinterpretation via pointer cast, which is technically strict-aliasing-sensitive in C.
- Heavy reliance on exact pixel outcomes can be flaky under precision differences, WARP, or emulation layers.
- Extension tests (`INTZ`, `RESZ`) are vendor-specific and may fail on otherwise valid implementations.

### Study notes
- This file is effectively executable documentation of D3D8 edge semantics.
- Read helper utilities first (`get_surface_readback`, `getPixelColor`, `check_rt_color_`) before individual tests.
- For behavior disputes, prioritize tests with explicit comments and `broken()` branches; those encode known native divergences.
- This chunk ends mid-`add_dirty_rect_test()`, so final dirty-rect conclusions require chunk 2/3.
