# Research: sources/gaming/wine/dlls/d3dx9_36/tests/surface.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/d3dx9_36/tests/surface.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/d3dx9_36/tests/surface.c/chunk-50e0fb178ab0-00001-of-00002_research.md` |
| 2 | 262144-272519 | `Docs/researches/chunks/sources/gaming/wine/dlls/d3dx9_36/tests/surface.c/chunk-50e0fb178ab0-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-50e0fb178ab0-00001-of-00002`

## CHUNK: `sources/gaming/wine/dlls/d3dx9_36/tests/surface.c` (bytes 0–262144, partial)

### Purpose
This chunk is a large Wine conformance test suite for D3DX9 surface/image behavior. It validates parsing, loading, conversion, filtering, color-keying, compression (DXT), and saving across many pixel formats and image containers (BMP/JPG/PNG/DDS/TGA/resource/memory/file).

### Important symbols and configuration
- Test helpers/macros:
  - `check_release`, `check_pixel_*`, `check_readback_pixel_4bpp`, `check_tga_image_info`, `check_tga_surface_load`.
  - `surface_readback` + `get_surface_readback()` for GPU surface readback through system-memory staging.
- Core test groups in this chunk:
  - `test_D3DXGetImageInfo()`: API return codes + format inference from files/resources/memory.
  - `test_dds_header_handling()`: DDS header validation, size checks, mip/depth/cubemap semantics, overflow edge cases.
  - `test_tga_header_handling()` / `test_load_surface_from_tga()`: TGA header interpretation, RLE rules, orientation bits, palette handling.
  - `test_format_conversion()`: explicit source→destination format conversions with known expected bytes.
  - `test_dxt_premultiplied_alpha()`: DXT2/4 premultiplied-alpha behavior vs DXT3/5 and SRGB filter ordering.
  - `test_color_key()`: cross-format color-key matching semantics (including SNORM/packed/compressed corner cases).
  - `test_D3DXLoadSurface()`: extensive parameter validation, rect/filter behavior, multisample surface quirks, conversion correctness.
  - `test_save_surface_to_dds()`, `test_save_surface_iffs()`, `test_D3DXSaveSurfaceToFile*()`: serialization format/header expectations and round-trip checks.
- Data-driven structure:
  - Very large static vectors/tables for expected pixels and expected HRESULT/format outcomes.
  - Frequent `todo_wine` markers document known Wine-vs-native divergences.

### Dependencies
- D3D9/D3DX9 APIs (`IDirect3DDevice9`, `IDirect3DSurface9`, `D3DXLoadSurface*`, `D3DXGetImageInfo*`, `D3DXSaveSurface*`).
- Wine test framework (`wine/test.h`: `ok`, `skip`, `todo_wine_if`, context push/pop).
- Test fixtures from headers:
  - `d3dx9_test_images.h` (embedded BMP/JPG/PNG/DDS/TGA byte arrays, palettes, expected filtered outputs).
  - `resources.h` (resource IDs).
  - `d3dx9tex.h` plus DDS/TGA structs and flags.

### Integration role
This is a behavioral contract for Wine’s `d3dx9_36` implementation. It encodes Windows-native edge behavior (including odd/legacy behavior), catching regressions in:
- image parser strictness/leniency,
- format mapping and conversion math,
- compressed texture handling,
- save/load interoperability and header correctness.

### Risks and notable edge coverage
- Integer-overflow-sensitive DDS size math.
- Ambiguous/legacy format mapping (paletted, SNORM, packed YUV, bump/luma formats).
- API success-with-no-op cases (e.g., multisampled render target write paths).
- Architecture-dependent behavior (`sizeof(void*) == 4` branches, 32-bit vs 64-bit expectations).
- Known native crash behaviors are documented and intentionally disabled (`if (0)` blocks).

### Study notes
- This file is highly table-driven; understanding the expected arrays is key to understanding conversion rules.
- `todo_wine` lines are effectively a backlog of compatibility gaps.
- The chunk appears to be only part 1/2; additional filter tests and possibly more save/load scenarios continue in the next chunk.

### Chunk 2: `chunk-50e0fb178ab0-00002-of-00002`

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
