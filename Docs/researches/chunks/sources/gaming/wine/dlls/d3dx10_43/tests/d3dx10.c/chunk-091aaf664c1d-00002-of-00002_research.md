### `sources/gaming/wine/dlls/d3dx10_43/tests/d3dx10.c` (chunk `chunk-091aaf664c1d-00002-of-00002`)

**Purpose**
- This chunk is the back half of Wine’s `d3dx10` conformance tests.
- It validates image/texture loading semantics, filter behavior, format decoding, sRGB conversion flags, texture-to-texture copy/load rules, font APIs, sprite APIs, effect creation APIs, and shader preprocessing.
- The `START_TEST(d3dx10)` tail shows this chunk is part of the main end-to-end test suite invocation.

**Important symbols and configuration**
- Texture/image loading paths:
  - `D3DX10CreateTextureFromMemory/File/Resource` (A/W variants)
  - `D3DX10_IMAGE_LOAD_INFO` fields: `FirstMipLevel`, `MipLevels`, `Filter`, `MipFilter`, `Format`, dimensions.
- Filter tests:
  - `test_image_filters()` with `D3DX10_FILTER_POINT/LINEAR/TRIANGLE/BOX`.
  - Explicit special-case expectations (box falling back to triangle/linear in non-power-of-two scenarios).
- Format/sRGB tests:
  - `test_dxt_formats()` for `DXT2/3/4/5` decode equivalence behavior.
  - `test_srgb_filter_flags()` for `D3DX10_FILTER_SRGB[_IN|_OUT]` with UNORM and float formats.
- Texture transfer logic:
  - `init_subresource_data()`, `create_texture_resource()`, `test_load_texture_from_texture()`.
  - Uses `D3DX10_TEXTURE_LOAD_INFO` and validates edge cases for mip/element ranges and boxes.
- Font/sprite/effect/shader API coverage:
  - `test_font()`, `test_sprite()`
  - `test_create_effect_from_memory/file/resource()`
  - `test_preprocess_shader()`
- Version/platform guards:
  - `D3DX10_SDK_VERSION` conditionals, `todo_wine`, `broken(...)`, `winetest_platform` checks.

**Dependencies**
- Direct3D10/DXGI COM interfaces (`ID3D10Device`, textures, SRVs, effects, blobs).
- D3DX10 helper APIs under test.
- Win32/GDI functions for font cross-checking (`GetTextMetrics`, `GetGlyphOutline`, `GetGlyphIndices`).
- Wine test framework macros/utilities (`ok`, `todo_wine`, `skip`, `winetest_push_context`, etc.).
- Test helper data/functions defined elsewhere in file: DDS blobs, expected pixel arrays, `check_*` helpers, resource module/file helpers.

**Integration role**
- Acts as a spec-capture layer for Wine’s `d3dx10_43` behavior compatibility against native D3DX10 quirks.
- Encodes expected HRESULTs, resource descriptors, and pixel outputs, including known native bugs and SDK-version drift.
- Provides regression protection for loader/filter/format/font/sprite/effect codepaths that are widely reused by D3D10-era games/tools.

**Risks and fragile areas**
- Heavy reliance on exact outputs and HRESULTs can be brittle across SDK versions/bitness/backend.
- Documented undefined/buggy native behaviors are intentionally preserved (e.g., LUT overread-like sRGB float behavior, version-specific font/sprite oddities).
- Many `todo_wine` markers indicate known mismatches; changes may flip expected outcomes and require careful triage.
- Some tests mention crash-prone ranges; implementation changes around bounds checks can alter behavior materially.
- COM lifetime correctness is critical; tests assert refcount-sensitive semantics.

**Study notes**
- Read this chunk as behavior documentation, not just unit checks: comments explain nuanced legacy compatibility rules.
- Prioritize these hotspots when modifying implementation:
  1. mip selection vs reported metadata (`FirstMipLevel` behavior),
  2. filter fallback rules for non-power-of-two scaling,
  3. sRGB flag handling across formats/architectures,
  4. `D3DX10LoadTextureFromTexture` validation short-circuits,
  5. font/sprite API call-order and error semantics.
- `START_TEST` order is useful for mapping failures to subsystem domains quickly.
