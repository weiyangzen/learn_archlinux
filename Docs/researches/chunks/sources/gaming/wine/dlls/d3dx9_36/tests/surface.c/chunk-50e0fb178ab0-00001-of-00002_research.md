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
