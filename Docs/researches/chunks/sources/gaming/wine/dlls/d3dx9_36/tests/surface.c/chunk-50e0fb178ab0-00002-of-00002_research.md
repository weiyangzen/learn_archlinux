### `sources/gaming/wine/dlls/d3dx9_36/tests/surface.c` (chunk `chunk-50e0fb178ab0-00002-of-00002`)

**Purpose**
- This chunk covers late-stage test logic for D3DX9 surface loading/filtering behavior, especially image resampling and `D3DX_FILTER_SRGB_IN/OUT` flag semantics.
- It also contains the `START_TEST(surface)` entrypoint wiring together all surface-related test routines.

**Important symbols / configuration**
- `test_image_filters()` tail: table-driven filter tests using `D3DXLoadSurfaceFromMemory()` across point/linear/triangle/box-like behavior with many `todo_wine_if(...)` expectations.
- `test_srgb_filter_flags()`:
  - Float and integer fixtures (`test_float4_*`, `test_a8r8g8b8*`) encode expected conversions.
  - 32-bit-specific expected outputs (`*_expected_32`) and `#if D3DX_SDK_VERSION <= 36` branch capture SDK-version-dependent quirks.
  - `flags` combinations tested: `D3DX_FILTER_NONE | D3DX_FILTER_SRGB_IN`, `...SRGB_OUT`, and both together.
- Architecture split: `sizeof(void *) == 4` switches expected outputs for x86 behavior differences.
- Validation path: surface lock/readback via `IDirect3DSurface9_LockRect()` + `check_test_readback(...)`.

**Dependencies**
- Direct3D9 COM APIs: `Direct3DCreate9`, `IDirect3D9_CreateDevice`, `IDirect3DDevice9_CreateOffscreenPlainSurface`, surface lock/unlock.
- D3DX9 helper API: `D3DXLoadSurfaceFromMemory`.
- Wine test framework helpers/macros: `ok`, `skip`, `todo_wine_if`, `winetest_push_context/pop_context`, `check_release`, `ARRAY_SIZE`.
- Local helpers referenced: `create_device`, `get_bpp_for_d3dformat`, `debug_d3dx_filter`, `check_test_readback`.

**Integration role**
- This chunk is the execution tail that verifies pixel-accurate behavior against known reference data and known divergence points.
- `START_TEST(surface)` orchestrates broader coverage (`test_D3DXGetImageInfo`, load/save tests, color key, filter tests, sRGB tests), so this file acts as a central regression harness for D3DX9 surface handling in Wine.

**Risks / noteworthy issues visible in chunk**
- In `test_srgb_filter_flags()`, surfaces are created per loop iteration but only one `check_release((IUnknown *)surf, 0);` appears after the loop; earlier `surf` instances may leak.
- The function tail in this chunk does not show device/window cleanup (`check_release(device)`, `DestroyWindow(hwnd)`), unlike neighboring tests; if truly absent in full file, that is a resource-lifetime risk.
- `todo_wine_if` marks multiple expected mismatches; these can hide regressions if TODO coverage grows without periodic reevaluation.
- Documented 32-bit LUT overread-like behavior for `1.5f` SRGB conversion indicates unstable legacy behavior across SDK versions.

**Study notes**
- The test data is intentionally precision-heavy; treat it as behavioral contract rather than “approximate” math checks.
- sRGB IN/OUT on float formats includes edge cases (`1.5f`, `-1.0f`) to probe clamping/NaN/Inf handling.
- The comments encode important inferred rules (e.g., when box filtering degenerates to triangle on non-power-of-two downscale); these are key for implementation parity.
