# Research: sources/gaming/wine/dlls/d3d9/tests/visual.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/d3d9/tests/visual.c`
Chunk count: 6

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/d3d9/tests/visual.c/chunk-a5167cd8425d-00001-of-00006_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/dlls/d3d9/tests/visual.c/chunk-a5167cd8425d-00002-of-00006_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/gaming/wine/dlls/d3d9/tests/visual.c/chunk-a5167cd8425d-00003-of-00006_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/gaming/wine/dlls/d3d9/tests/visual.c/chunk-a5167cd8425d-00004-of-00006_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/gaming/wine/dlls/d3d9/tests/visual.c/chunk-a5167cd8425d-00005-of-00006_research.md` |
| 6 | 1310720-1336514 | `Docs/researches/chunks/sources/gaming/wine/dlls/d3d9/tests/visual.c/chunk-a5167cd8425d-00006-of-00006_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-a5167cd8425d-00001-of-00006`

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

### Chunk 2: `chunk-a5167cd8425d-00002-of-00006`

## CHUNK: `sources/gaming/wine/dlls/d3d9/tests/visual.c` (bytes 262144–524288)

### Purpose
This chunk is a dense conformance/regression block for D3D9 rendering semantics in Wine/wined3d. It validates shader behavior, fixed-function pipeline behavior, texture/sampler edge cases, stencil/cull interactions, and driver-quirk compatibility using pixel-readback assertions.

### Important symbols and configuration
- Test scaffolding patterns:
  - `create_window()`, `create_device()`, `Direct3DCreate9()`
  - `ok()`, `skip()`, `todo_wine`, `broken()` for expected/quirky outcomes
  - `getPixelColor()`, `color_match()` for framebuffer verification
- Capability gates:
  - `caps.VertexShaderVersion`, `caps.PixelShaderVersion`
  - `caps.TextureCaps` (`D3DPTEXTURECAPS_CUBEMAP`, `NONPOW2CONDITIONAL`, `POW2`)
  - `caps.TextureOpCaps` (`D3DTEXOPCAPS_BUMPENVMAP`, `...LUMINANCE`)
- Major test functions visible:
  - `test_constant_clamp_vs`, `constant_clamp_ps_test`
  - `dp2add_ps_test`, `cnd_test`, `nested_loop_test`
  - `pretransformed_varying_test`, `test_compare_instructions`, `test_vshader_input`
  - `srgbtexture_test`, `test_shademode`, `test_blend`
  - `fixed_function_decl_test`, `test_vshader_float16`
  - `conditional_np2_repeat_test`, `vface_register_test`
  - `fixed_function_bumpmap_test`, `stencil_cull_test`, `test_fragment_coords`
  - Start of `test_pointsize` (truncated in this chunk)
- Heavy use of inline shader bytecode (`vs_1_1/2_0/3_0`, `ps_1_x/2_0/3_0`) to probe exact instruction semantics (`cnd`, `dp2add`, `slt/sge`, loops, `vFace`, `vPos`).

### Dependencies
- D3D9 COM interfaces (`IDirect3DDevice9`, textures/surfaces/shaders/decls/VBs).
- Local helper utilities not defined in this chunk: `adapter_is_warp`, `fill_surface`, `generate_bumpmap_textures`, `float_to_int`, etc.
- Implicit dependency on hardware/driver behavior; many assertions include vendor/WARP exceptions.

### Integration role
This chunk is core compatibility coverage for Wine’s D3D9 path. It encodes Windows-observed behavior (including undefined/quirky cases) so wined3d changes can be regression-tested against real-driver expectations, not just spec-ideal behavior.

### Risks and fragility
- High flake risk from pixel-exact checks, precision variance, and sampler/state quirks.
- Driver-specific undefined-input behavior is intentionally tolerated (`broken()`), which can hide regressions if overused.
- Large state surface (render states, declarations, shaders, texture stages) increases chance of state-leak bugs between tests.
- Performance-heavy segments (large texture lock/fill loops, many draws) can slow CI.

### Study notes
- Treat each function as a behavior contract for one D3D9 corner case.
- Pay special attention to:
  - Constant clamping differences between shader models.
  - `cnd` + `coissue` anomalies in `ps_1.x`.
  - Input declaration mismatches and undefined stream handling.
  - sRGB sampler state interpretation differences across vendors.
  - Fixed-function declaration conversion rules (`D3DCOLOR`, `UBYTE4N`, `USHORT4N`, `FLOAT16_4`).
- This chunk starts and ends mid-function, so full setup/teardown context for the first and last tests is incomplete here.

### Chunk 3: `chunk-a5167cd8425d-00003-of-00006`

## `sources/gaming/wine/dlls/d3d9/tests/visual.c` (chunk `a5167cd8425d-00003-of-00006`)

### Purpose
This chunk is a dense conformance block for D3D9 visual behavior in Wine/wined3d. It validates fixed-function and shader pipeline semantics by rendering known patterns, reading back pixels, and comparing against expected colors/sizes with vendor-tolerant paths (`broken()`, `todo_wine_if()`).

### Important symbols / configuration under test
- Device/caps gating:
  - `D3DCAPS9` checks such as `MaxPointSize`, `NumSimultaneousRTs`, `PixelShaderVersion`, `VertexShaderVersion`, `TextureOpCaps`, `PrimitiveMiscCaps`.
- Render-state heavy tests:
  - Point behavior: `D3DRS_POINTSIZE`, `POINTSIZE_MIN/MAX`, `POINTSPRITEENABLE`, `POINTSCALEENABLE`, attenuation coefficients `POINTSCALE_A/B/C`.
  - Depth behavior: `ZENABLE`, `ZWRITEENABLE`, `ZFUNC`, clipping and viewport behavior.
  - Alpha/color pipeline: `ALPHATESTENABLE`, `ALPHAFUNC`, `ALPHAREF`, `TEXTUREFACTOR`, `SRGBWRITEENABLE`, texture-stage ops (`D3DTOP_*`, `D3DTSS_*`).
- Shader paths:
  - VS/PS assembly blobs for MRT, special math (`sincos`, `loop`/`aL`, `sgn`), depth sampling (`INTZ`), Fetch4 sampling behavior (`GET4`/`GET1` via `D3DSAMP_MIPMAPLODBIAS`), and shadow/depth texture reads.
- Format coverage:
  - Color/float formats (`R16F`, `A32B32G32R32F`, etc.), YUV (`UYVY`, `YUY2`, `YV12`, `NV12`), depth/stencil and vendor FOURCC formats (`INTZ`, `DF16`, `DF24`, `NVDB`).

### Dependencies
- Direct3D9 COM interfaces and runtime behavior (`IDirect3D9`, `IDirect3DDevice9`, surfaces/textures/shaders).
- Wine test harness macros and helpers:
  - Assertions/control: `ok`, `skip`, `broken`, `todo_wine_if`, `winetest_push_context`.
  - Utility helpers: `create_window`, `create_device`, `getPixelColor`, `get_rt_readback`, `color_match`, `get_readback_color`, `release_surface_readback`.
- Backend/driver variance is explicitly modeled (NVIDIA/AMD/Intel/WARP-specific branches and tolerances).

### Integration role
This file functions as a regression net for wined3d backend correctness across:
- Fixed-function emulation.
- Shader model behavior and instruction edge cases.
- Render target/depth-stencil aliasing/blitting semantics.
- Legacy vendor extensions/quirks that real Windows drivers exposed and applications may rely on.

### Risks / fragile areas visible in this chunk
- High vendor-quirk tolerance can hide real regressions if “expected broken” paths become too broad.
- Heavy reliance on undefined/extension behavior (`GET4`, `INTZ`, `NVDB`) makes cross-driver stability difficult.
- Several tests intentionally accept divergent outcomes, so interpretation requires backend + GPU context.
- Two suspicious code points worth re-checking:
  - `ps` release in one loop uses `IDirect3DVertexShader9_Release(ps)` (type-mismatched API call, though COM `Release` slot compatibility may mask it).
  - `stream_test()` reset path appears to use `act.idxColor` / `act.idxInstance` where stream index fields likely should be `act.strColor` / `act.strInstance`.

### Study notes
- Best reading order in this chunk:
  1. Point sprite/point size block (state interaction baseline).
  2. MRT and pixelshader blending tests (RT write semantics).
  3. Texop/YUV/depth/fetch4/shadow blocks (format + sampling edge behavior).
- When debugging failures, correlate by capability gates first; many “failures” are intentionally skipped or tolerated by adapter profile.
- This chunk ends mid-`unbound_sampler_test`, so final expectations/setup for that test are not present here.

### Chunk 4: `chunk-a5167cd8425d-00004-of-00006`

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

### Chunk 5: `chunk-a5167cd8425d-00005-of-00006`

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

### Chunk 6: `chunk-a5167cd8425d-00006-of-00006`

### CHUNK Notes: [sources/gaming/wine/dlls/d3d9/tests/visual.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/d3d9/tests/visual.c)

- **Scope of this chunk**
  - Tail of texture-transform validation logic, then full `test_lighting_matrices()`, `test_generated_texcoords()`, `test_blit_format_conversion()`, and `START_TEST(visual)` registration block.

- **Purpose**
  - Verifies nuanced D3D9 visual behavior against native expectations:
  - Texture coordinate generation/transform behavior across FFP and shader combinations.
  - Lighting dependence on view/world transforms and cache invalidation on view changes.
  - Generated texcoords for `D3DTSS_TCI_*` modes.
  - `StretchRect` format-conversion correctness across integer/float render-target formats.
  - Central test entrypoint wires this and many other visual tests into one suite.

- **Important symbols / configuration**
  - Texture transform path:
  - `D3DTSS_TEXTURETRANSFORMFLAGS`, `D3DTSS_TEXCOORDINDEX`, `D3DTTFF_COUNT2..4`, `D3DTTFF_PROJECTED`.
  - `VS_MODE_*` and `PS_MODE_*` permutation loops; special-case skip for known native oddities.
  - Expected values computed with wrapping behavior (`modff`) and projected divide rules.
  - Lighting matrix test:
  - `D3DLIGHT9` spot light at index `123`, `D3DRS_SPECULARENABLE=TRUE`, material power `1.0f`.
  - Explicit `D3DTS_WORLD` then later `D3DTS_VIEW` update to confirm lighting response.
  - Generated texcoords test:
  - Pixel shader 1.1 passes `t0` to output.
  - `D3DTSS_TCI_CAMERASPACEPOSITION`, `...NORMAL`, `...REFLECTIONVECTOR`, `...SPHEREMAP`.
  - Format conversion test:
  - Texture RT pairs with formats including `A8R8G8B8`, `X8R8G8B8`, `R5G6B5`, `A32B32G32R32F`.
  - Uses nontrivial clear `RECT` to avoid optimization masking conversion path.

- **Dependencies**
  - Direct3D9 COM APIs (`IDirect3DDevice9`, textures/surfaces/shaders/vertex declarations).
  - Wine test infrastructure: `ok`, `skip`, `trace`, `winetest_push_context/pop_context`, readback helpers (`get_rt_readback`, `get_readback_color`, `get_readback_vec4`, `release_surface_readback`), `color_match`, `compare_vec4`.
  - Standard math/memory utilities (`fabsf`, `modff`, `memcpy`, `memset`, `memcmp`).

- **Integration role**
  - Acts as regression guardrail for `wined3d`/D3D9 correctness in visually observed pipeline behavior.
  - `START_TEST(visual)` exposes these cases as part of a very broad visual conformance run and logs adapter identity to contextualize failures.

- **Risks / fragility**
  - Hardcoded pixel expectations can be sensitive to driver/runtime variation.
  - Multiple comments acknowledge native quirks/bugs; some cases are skipped or `todo_wine`.
  - Tolerance-based checks and neighbor-texel sampling caveat indicate precision/sampling instability risk.
  - Large monolithic test entrypoint can make failures noisy without context filtering.

- **Study notes**
  - Focus on how expected texcoords are derived per mode; this encodes native D3D9 behavior assumptions.
  - Lighting test is a good reference for matrix-space semantics: light affected by view, not world.
  - Format-conversion test cases provide concrete byte/float expected outputs useful for backend conversion debugging.
  - `START_TEST(visual)` call list is useful for mapping adjacent coverage areas when triaging regressions.
