# Research: sources/gaming/wine/dlls/d3dx9_36/d3dx_helpers.c

Source group: `group-018686-e08d67aada9c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/d3dx9_36/d3dx_helpers.c`

**Purpose**
- Core implementation of Wine’s D3DX image/pixel helper layer for `d3dx9_36`: format metadata lookup, DDS/WIC/TGA image load/save, mip sizing, pixel conversion, filtering, color keying, and BCn/DXT compress/decompress paths.

**Important symbols / configuration**
- `formats[]`: authoritative per-format descriptor table (`bits`, shifts, block geometry, component types, flags). Most conversion logic depends on this table.
- Filter flags + validation:
  - `d3dx_validate_filter()`
  - Wine-only flags: `D3DX_FILTER_PMA_IN/OUT`, mapped by `d3dx_conv_flags_from_filter()`.
- Format mapping tables:
  - `wic_pixel_formats[]` (WIC GUID <-> D3DX format)
  - `dds_pixel_formats[]` (DDS pixel format signature <-> D3DX format)
  - `d3dx_pixel_format_id_from_dxgi_format()`
- Image init/load pipeline:
  - `d3dx_image_init()` dispatches by signature to WIC / DDS / TGA.
  - DDS paths support optional DX10 header (`D3DX_IMAGE_SUPPORT_DXT10`).
- Save pipeline:
  - `d3dx_save_pixels_to_memory()` chooses target-compatible format, converts, then serializes via DDS/TGA headers or WIC.
- Conversion/filter pipeline:
  - `d3dx_load_pixels_from_pixels()` handles copy/convert/stretch/color-key/compressed cases.
  - Uses `bcdec` for decompression and `stb_dxt` for compression.

**Dependencies**
- Wine/Win32 COM + imaging stack: `ole2.h`, `wincodec.h`, `WICCreateImagingFactory_Proxy`.
- Internal header contract: `d3dx_helpers.h` enums/structs/helpers.
- Embedded third-party codecs:
  - `bcdec.h` (`BCDEC_IMPLEMENTATION`)
  - `stb_dxt.h` (`STB_DXT_IMPLEMENTATION`)

**Integration role**
- Shared utility backend likely used by multiple D3DX9 texture/image entry points (load from memory/file/resource, format conversion, mip/subresource preparation).
- Bridges legacy D3DX formats with DXGI/WIC/DDS representations.

**Risks / sharp edges**
- Large monolithic conversion path with many special cases; regressions are easy when adding formats.
- Multiple `FIXME`/`E_NOTIMPL` branches (unsupported save/load/convert combinations).
- D3DX10/11 compatibility quirks are intentionally emulated (e.g., DXT2/4 handling, info-only DDS size leniency), which can differ from strict validation expectations.
- `box_filter_argb_pixels()` appears to apply PMA/sRGB input transforms to `color.value` in inner sampling steps where `tmp.value` would be expected; worth targeted verification.
- WIC JPEG quality tuning is explicitly unimplemented (`FIXME`).
- `d3dx_load_file()` uses `GetFileSize`/single allocation (32-bit size behavior and large-file limits).

**Study notes**
- When adding a format: update `enum d3dx_pixel_format_id` + `formats[]` + WIC/DDS/DXGI mapping tables + conversion support predicates.
- For compressed formats, rectangle alignment (`unaligned_rect`) and block math are critical; many paths depend on exact block handling.
- Good test targets: color key on low-bit formats, PMA+sRGB roundtrips, partial-block compressed updates, starting mip offset logic.

---

## `sources/gaming/wine/dlls/d3dx9_36/d3dx_helpers.h`

**Purpose**
- Public/internal contract for the helper implementation: DDS constants/structs, D3DX image/pixel/format enums, conversion capability predicates, and function prototypes.

**Important symbols / configuration**
- DDS layout/constants:
  - `struct dds_pixel_format`, `struct dds_header`, `DDS_*` flags/caps.
- Core type system:
  - `enum d3dx_pixel_format_id` (indexes into `formats[]` in `.c`)
  - `enum component_type`, `enum format_flag`, `struct pixel_format_desc`
  - Format aliases (`BC1/2/3`, SNORM aliases) map to canonical IDs.
- Pixel/image containers:
  - `struct d3dx_pixels`, `struct d3dx_image`, `struct d3dx_subresource_data`
- Behavior flags:
  - `D3DX_IMAGE_INFO_ONLY`, `D3DX_IMAGE_SUPPORT_DXT10`
  - conversion flags (`CONV_FLAG_*`) used internally.
- Inline gates that drive conversion routing:
  - `is_compressed_format`, `is_index_format`, `is_conversion_from_supported`, `is_conversion_to_supported`, `format_types_match`.

**Dependencies**
- Win32 base types from `windef.h` (`RECT`) and `wingdi.h` (`PALETTEENTRY`).
- Consumed directly by `d3dx_helpers.c` and callers in the D3DX module.

**Integration role**
- Defines ABI/behavior contract between image-loading entry points and low-level pixel conversion code.
- Encodes key policy decisions (what formats are convertible, compressed, internal-only, DXGI-only).

**Risks / sharp edges**
- Enum order is semantically significant (used as table index in `.c`); reordering breaks format mapping.
- `is_pow2()` implementation returns true for `0` (`!(0 & -1)`), while comment says zero should be false.
- `format_types_match()` requires exact `flags` equality, which may reject otherwise compatible representations if flags differ.
- Duplicate prototype of `debug_d3dx_image_file_format()` appears in header (harmless but noisy).

**Study notes**
- Treat this header as the source of truth for format identity and helper API; `.c` logic assumes these definitions exactly.
- Any new format work should start here, then propagate to the `.c` tables and switch mappings consistently.

