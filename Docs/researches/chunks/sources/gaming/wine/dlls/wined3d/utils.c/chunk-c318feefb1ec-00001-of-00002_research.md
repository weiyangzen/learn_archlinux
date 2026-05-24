## `sources/gaming/wine/dlls/wined3d/utils.c` (chunk `0-262144`, partial)

### Purpose
Core utility hub for WineD3D format handling and diagnostics. This chunk primarily builds the format database (base metadata, GL/Vulkan mappings, caps probing, fixups, typeless behavior), plus helper conversions/decompression and debug string utilities used across runtime initialization and rendering paths.

### Important symbols / configuration
- Format indexing + metadata tables:
  - `format_index_remap`, `formats`, `typed_formats`, `typeless_depth_stencil_formats`
  - `format_block_info`, `format_texture_info`, `format_vertex_info`, `format_srgb_info`, `format_plane_info`, `format_base_flags`, `ddi_formats`
- Capability/init pipeline:
  - `wined3d_adapter_init_format_info()`
  - `wined3d_adapter_gl_init_format_info()`
  - `wined3d_adapter_vk_init_format_info()`
  - `wined3d_adapter_no3d_init_format_info()`
- GL probing/validation:
  - `init_format_fbo_compat_info()`, `check_fbo_compat()`, `query_internal_format()`, `init_format_filter_info()`
- Conversion/decompression:
  - BC/DXT decode: `decompress_dxtn*`, `decompress_bc*`
  - RGTC decode: `decompress_rgtc_block()`, `decompress_bc4()`
  - Upload/download converters: e.g. `convert_*`, `x8_d24_unorm_upload/download()`
- Fixup system:
  - `create_color_fixup_desc_from_string()`, `apply_format_fixups()`, complex fixups for YUV/P8
- Runtime helpers:
  - `wined3d_get_format()`, `wined3d_get_typed_format_id()`, `wined3d_format_calculate_pitch/size()`
- Diagnostics:
  - many `debug_*` printers, `dump_color_fixup_desc()`
- Matrix/FFP helpers:
  - `compute_texture_matrix()`, `get_texture_matrix()`, `get_modelview_matrix()`

### Dependencies
- Internal headers: `wined3d_private.h`, `wined3d_gl.h`, `wined3d_vk.h`
- OpenGL extension/feature flags and FBO/shader APIs.
- Vulkan format/property queries (`vkGetPhysicalDeviceFormatProperties`, image format properties).
- Win32 display/adapter APIs: `EnumDisplayDevicesW`, `D3DKMTOpenAdapterFromGdiDisplayName`, `D3DKMTCloseAdapter`.
- Shader/fragment backend callbacks (`shader_get_caps`, color-fixup support checks).

### Integration role
- Provides canonical per-format capability data consumed by resource creation, view creation, texture upload/download, shader IO, and feature checks.
- Bridges D3D-style formats to backend-native GL/Vulkan formats with extension-aware fallbacks.
- Performs startup-time empirical tests (FBO attachability, blending/filtering behavior, depth bias scale, viewport/fill conventions) to correct driver-report inaccuracies.

### Risks / fragility
- Large static tables must stay consistent across enums, typeless mappings, caps, and remap indices; drift can silently misclassify formats.
- Behavior depends heavily on extension gating and driver quirks; probe code is complex and can regress on unusual drivers.
- Precision/semantic compromises are explicitly documented in some converters (not exact round-trip for some SNORM/bump formats).
- YUV/Apple 422 handling includes endianness/history caveats and multiple fallback paths.
- Some format support is intentionally disabled for compatibility (policy-based, not pure hardware capability).
- Chunk ends mid-function (`wined3d_format_pack`), so packing/unpacking logic is incomplete in this view.

### Study notes
- Read init order as a pipeline: base info → block/decompress/sRGB/planar → backend-specific texture/vertex caps → fixups/probing → typeless synthesis.
- Track caps as per-resource-type bitfields (`TEX_1D/2D/3D/CUBE/RB/BUFFER`) rather than global format flags.
- For debugging behavior mismatches, start at `apply_format_fixups()`, `init_format_fbo_compat_info()`, and `query_internal_format()`.
- Next chunk should be reviewed to complete `wined3d_format_pack` and any trailing utility logic.
