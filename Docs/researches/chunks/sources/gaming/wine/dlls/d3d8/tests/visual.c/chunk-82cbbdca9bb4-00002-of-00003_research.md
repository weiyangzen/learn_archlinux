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
