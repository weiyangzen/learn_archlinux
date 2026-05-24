## `sources/gaming/wine/dlls/d3d9/tests/visual.c` (CHUNK 1/6)

### Purpose
This chunk is the core of Wine’s D3D9 visual conformance test harness. It renders known patterns, reads pixels back, and validates behavior against expected colors/depth with tolerances. It focuses on driver-visible semantics (fog, clear, texture formats, mipmaps, stretch/blit, shaders, clipping, multisample resolve, etc.), not exact rasterization.

### Important symbols and configuration
- Core helpers:
  - `create_window()`, `create_device()`, `cleanup_device()`, `init_test_context()`, `reset_device()`
  - `get_rt_readback()`, `release_surface_readback()`, `get_readback_color()`, `getPixelColor()`
  - `compare_uint()`, `color_match()`, `compare_float()`, `compare_vec4()`
- Core structs:
  - `vec2`, `vec3`, `vec4`
  - `d3d9_test_context`
  - `surface_readback`
- Test assertion wrappers:
  - `check_rt_color*` macros + `check_rt_color_()` to support normal, todo, and broken expectations.
- Device/adapter probes:
  - `adapter_is_warp()`, `adapter_is_amd()`, `device_is_d3d10()`
- State-heavy behavior under test:
  - Render states: `D3DRS_LIGHTING`, `ZENABLE`, `ZFUNC`, `FOG*`, `SCISSORTESTENABLE`, `COLORWRITEENABLE`, `SRGBWRITEENABLE`, `SPECULARENABLE`, `LOCALVIEWER`, etc.
  - Texture/sampler: address modes, filter modes, mip/filter/LOD/maxmip, bump env matrix (`D3DTSS_BUMPENVMAT*`)
  - Resource types and pools: RT surfaces/textures, offscreen plain surfaces, system/default pools, lockable depth formats.
  - Shader assembly paths: VS 1.1/2.0, PS 1.1/1.4/2.0 bytecode.

### Major test groups present in this chunk
- Basic sanity and readback: `test_sanity`
- Fixed-function lighting/specular matrix behavior: `lighting_test`, `test_specular_lighting`
- Clear semantics and edge cases: `clear_test`, `test_clear_different_size_surfaces`
- `ColorFill` coverage across pools/formats/block formats/floats: `color_fill_test`
- Shader instruction semantics: `test_mova`, `texdepth_test`, `texkill_test`, `texbem_test`
- Fog behavior matrix:
  - fixed-function: `fog_test`
  - with shaders: `fog_with_shader_test`
- Cubemap addressing behavior independent of addressing mode: `test_cube_wrap`
- Offscreen RT rendering + sampling: `offscreen_test`
- Depth clipping/range correctness: `z_range_test`
- `StretchRect` behavior and invalid-call matrix:
  - general: `stretchrect_test`
  - multisample paths and format conversion: `test_multisample_stretch_rect`
- Mipmap behavior: `maxmip_test`, `test_generate_mipmap`, start of `test_mipmap_autogen` (truncated mid-function)

### Dependencies
- External APIs: Win32 (`HWND`, window creation), Direct3D9 COM interfaces (`IDirect3D9`, `IDirect3DDevice9`, surfaces, textures, shaders).
- Test framework: `utils.h` + Wine test macros (`ok`, `skip`, `trace`, `broken`, `todo_wine_if`).
- Standard libs: `math.h`, `stdint.h`, `limits.h`, `stdbool.h`.

### Integration role
This file acts as a behavioral contract for Wine D3D9/wined3d against Windows/driver behavior, including known vendor quirks. It is designed to catch regressions in render-state semantics, format handling, and shader/fixed-function interoperability.

### Risks and fragility
- Hardware/driver variance is significant; tests rely on tolerances and `broken()` branches.
- Many expectations are based on empirical Windows behavior; comments note vendor-specific anomalies (NVIDIA/AMD/WARP).
- Readback-based visual tests can be timing/precision sensitive.
- `compare_float()` uses type-punning via pointer cast (strict-aliasing concern in standard C, though common in test code).
- Large monolithic test function set increases maintenance cost and cross-test state leakage risk if cleanup/state reset is missed.

### Study notes
- This chunk is infrastructure + a broad first half of scenarios; `test_mipmap_autogen()` is incomplete here, so final expectations/cleanup continue in later chunks.
- For understanding intent, comments are high-value: they document exact Windows behavior assumptions and why some cases are `todo`/`broken`.
- If triaging failures, first classify by capability gate (`CheckDeviceFormat`, shader model, caps flags) before assuming logic regressions.
