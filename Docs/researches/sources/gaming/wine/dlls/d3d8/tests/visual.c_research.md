# Research: sources/gaming/wine/dlls/d3d8/tests/visual.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/d3d8/tests/visual.c`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/d3d8/tests/visual.c/chunk-82cbbdca9bb4-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/dlls/d3d8/tests/visual.c/chunk-82cbbdca9bb4-00002-of-00003_research.md` |
| 3 | 524288-563081 | `Docs/researches/chunks/sources/gaming/wine/dlls/d3d8/tests/visual.c/chunk-82cbbdca9bb4-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-82cbbdca9bb4-00001-of-00003`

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

### Chunk 2: `chunk-82cbbdca9bb4-00002-of-00003`

## CHUNK Notes — `sources/gaming/wine/dlls/d3d8/tests/visual.c` (bytes 262144–524288)

### Purpose
This chunk is a large mid/late section of Wine’s D3D8 visual regression suite. It validates runtime-visible behavior (pixel colors, copy/update semantics, caps-dependent paths) across many Direct3D 8 subsystems, with heavy focus on driver-quirk compatibility and Windows parity.

### Important symbols / configuration
- Core assertion pattern:
  - `ok(...)`, `skip(...)`, `todo_wine`, `broken(...)` for expected/known deviations.
- Common helpers used repeatedly:
  - `create_window()`, `create_device(...)`, `getPixelColor(...)`, `color_match(...)`
  - `get_surface_readback(...)`, `get_readback_color(...)`, `release_surface_readback(...)`
- High-impact API/state surfaces in this chunk:
  - Texture upload/dirty tracking: `LockRect`, `AddDirtyRect`, `UpdateTexture`, `CopyRects`
  - Resource pools: `D3DPOOL_SYSTEMMEM`, `D3DPOOL_MANAGED`, `D3DPOOL_DEFAULT`
  - Lock flags: `D3DLOCK_READONLY`, `D3DLOCK_NO_DIRTY_UPDATE`, `D3DLOCK_DISCARD`, `D3DLOCK_NOOVERWRITE`
  - Fixed-function and shader state: FVF, TSS (`D3DTSS_*`), render states (`D3DRS_*`), fog, point-size, alpha test
  - Capability gates: `GetDeviceCaps`, `CheckDeviceFormat`, `CheckDeviceMultiSampleType`
- Notable test functions in this chunk:
  - Dirty/update behavior: texture dirty rect cases (continuation), `test_buffer_no_dirty_update()`, `test_updatetexture()`
  - Format handling: `test_3dc_formats()`, `test_signed_formats()`
  - Fog behavior: `test_fog_interpolation()`, `test_negative_fixedfunction_fog()`, `test_table_fog_zw()`
  - Rasterization/state correctness: `test_pointsize()`, `test_texcoordindex()`, `test_fixed_function_fvf()`, `test_shademode()`, `test_color_vertex()`, `test_color_clamping()`, `test_alphatest()`
  - MSAA/swapchain/RT behavior: `test_multisample_mismatch()`, `test_multisample_init()`, `test_sample_mask()`, `test_flip()`, `test_backbuffer_resize()`
  - Vertex/pipeline edge cases: `test_vshader_input()`, `test_uninitialized_varyings()`, `test_max_index16()`, `test_drawindexedprimitiveup()`, `test_sysmem_draw()`
  - Synchronization: `test_map_synchronisation()`, `test_dynamic_map_synchronization()` (begins here, truncated)

### Dependencies
- Direct3D8 COM interfaces (`IDirect3D8`, `IDirect3DDevice8`, texture/surface/buffer/shader interfaces).
- Wine test framework macros and utilities (`ok/skip/todo_wine/broken` etc.).
- Hardware/driver-specific behavior assumptions are explicitly encoded (NVIDIA/AMD/WARP notes, caps checks).

### Integration role
- Acts as compatibility contract tests for Wine’s D3D8 + wined3d backend.
- Provides regression coverage for historically broken paths (explicit comments call out prior regressions).
- Encodes expected behavior differences where Windows/driver divergence exists, preventing overfitting to one vendor.

### Risks / fragile areas
- Pixel-exact checks are sensitive to backend precision, filtering, provoking vertex rules, and shader translation details.
- Some tests depend on undocumented/quirky driver behavior (explicit AMD/NVIDIA/WARP conditionals).
- Timing-based synchronization tests (`QueryPerformanceCounter`) can be flaky across slow/virtualized environments.
- Partial chunk starts/ends inside broader test flows; setup assumptions from earlier/later code matter.

### Study notes
- For behavior model extraction, group tests by domain:
  1. Resource lifetime + dirty propagation
  2. Format conversion/upload path
  3. Fixed-function interpolation/fog/point-size
  4. Shader input/varying initialization
  5. Swapchain/MSAA semantics
- Pay attention to where expected results permit `broken(...)`; these indicate known Windows driver variance that Wine intentionally tolerates.
- `UpdateTexture` and dirty-rect tests are especially valuable for understanding CPU/GPU copy ownership and upload triggers in D3D8 semantics.

### Chunk 3: `chunk-82cbbdca9bb4-00003-of-00003`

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
