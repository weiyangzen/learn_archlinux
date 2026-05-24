# Research: sources/graphics/mesa/src/mesa/main/texgetimage.h

Source group: `group-021620-d5a19ecf1e29`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/mesa/main/texgetimage.c`

- **Purpose**: Implements Mesa’s readback path for texture images: `glGetTexImage`, `glGetnTexImageARB`, DSA variants (`glGetTextureImage`, `glGetTextureSubImage`), and compressed equivalents. Handles both full-image and sub-image retrieval, including format conversion and PBO writes.
- **Important symbols / configuration**:
  - Format-specific readers: `get_tex_depth`, `get_tex_depth_stencil`, `get_tex_stencil`, `get_tex_ycbcr`, `get_tex_rgba`.
  - Fast path: `get_tex_memcpy` for compatible uncompressed formats/targets.
  - Conversion helpers: `teximage_needs_rebase`, `_mesa_base_pack_format`, compressed/uncompressed RGBA conversion helpers.
  - Validation pipeline: `legal_getteximage_target`, `dimensions_error_check`, `pbo_error_check`, `teximage_error_check`, `common_error_check`, `getteximage_error_check`, `gettexsubimage_error_check`, `getcompressedteximage_error_check`.
  - Core dispatch: `get_texture_image` and `get_compressed_texture_image`.
  - Relies heavily on `ctx->Pack` state (row strides, skip, byte-swap, PBO object).
- **Dependencies**:
  - State tracker texture mapping: `st_MapTextureImage`, `st_UnmapTextureImage`, `st_GetTexSubImage`.
  - Mesa format/pack utilities: `_mesa_format_convert`, `_mesa_image_address`, `_mesa_image_row_stride`, `_mesa_compute_compressed_pixelstore`, `_mesa_validate_pbo_access`, `_mesa_swap_bytes_2d_image`, `_mesa_apply_rgba_transfer_ops`.
  - Texture object/image selectors and validation helpers from core Mesa.
- **Integration role**: This is the CPU/software fallback and validation-heavy bridge between API entrypoints and backend texture storage. It normalizes API semantics across legacy bind-to-edit and DSA paths, cube-map face handling, compressed block rules, and PBO/client-memory safety.
- **Risks / sharp edges**:
  - Complex branching by target/format/type increases regression risk (especially cube map, array, compressed block alignment, and integer-vs-noninteger format checks).
  - Memory allocation and map failures are handled, but repeated per-slice conversions can be costly for large textures.
  - Subtle data correctness areas: byte swapping (`Pack.SwapBytes`), clamping rules (`type_needs_clamping`), and rebase swizzles for luminance/intensity legacy formats.
  - Compressed bounds checking uses computed packed size; any mismatch with pixelstore math could cause under/over-check behavior.
- **Study notes**:
  - Read flow in order: public entrypoint -> error-check helper chain -> `get_texture_image` / `get_compressed_texture_image` -> format-specific worker.
  - Compare cube map handling in uncompressed vs compressed paths (face stride and `zoffset` semantics).
  - Focus on how transfer ops are applied only via float intermediate path in `get_tex_rgba_uncompressed`.

### FILE: `sources/graphics/mesa/src/mesa/main/texgetimage.h`

- **Purpose**: Public/internal header exposing texture readback-related interfaces used across Mesa main code.
- **Important symbols / configuration**:
  - Declares `_mesa_base_pack_format`.
  - Declares software subimage fallback `_mesa_GetTexSubImage_sw`.
  - Declares `_mesa_get_compressed_texture_image(...)` with a `dsa` flag.
- **Dependencies**: Forward declares `gl_context`, `gl_texture_image`, `gl_texture_object`; includes `util/glheader.h` for GL types/enums.
- **Integration role**: Defines callable boundary for other modules to trigger texture image pack/readback helpers without including full implementation details.
- **Risks / sharp edges**:
  - The header declares `_mesa_get_compressed_texture_image`, but in the provided `.c` file the visible implementation is `static get_compressed_texture_image(...)` with different signature; this suggests potential declaration/definition drift or implementation located elsewhere. Worth verifying linkage consistency.
- **Study notes**:
  - Track all call sites of `_mesa_GetTexSubImage_sw` and `_mesa_get_compressed_texture_image` to confirm which path is actually used by drivers/state tracker.
  - Validate whether this header is transitional legacy API surface or still actively consumed by current call graph.

