### `sources/gaming/wine/dlls/wined3d/utils.c` (CHUNK `chunk-c318feefb1ec-00002-of-00002`)

**Purpose**
- This chunk is a dense utility layer for `wined3d`: pixel/format packing, fixed-function pipeline (FFP) shader key generation, matrix math, debug helpers, and a buddy-style allocator.
- It converts high-level D3D-style state into backend-ready values (GL/Vulkan shader keys, packed pixel payloads, texture unit ranges, etc.).

**Important symbols and configuration**
- Format/color conversion:
- `wined3d_format_colour_to_vk()`: emits `VkClearColorValue` as `int32[]` vs `float32[]` based on `WINED3D_FORMAT_ATTR_INTEGER`.
- `wined3d_format_convert_from_float()`: central float-to-format packer; handles sRGB remap, selected depth/stencil formats, normalized integer formats, 16/32-bit float formats.
- `wined3d_format_get_float_color_key()`: converts integer color-key bounds into float ranges with half-step “slop”.
- `pixelformat_for_depth()`: maps display depth (`8/15/16/24/32`) to specific `WINED3DFMT_*`.
- Data movement:
- `wined3d_format_copy_data()`: block-aware copy across row/slice pitches, with fast-path contiguous memcpy.
- FFP fragment shader keying:
- `wined3d_ffp_get_fs_settings()`: derives per-stage color/alpha ops, args, projection, fog mode, sRGB write behavior, color key enable, texcoord init mask, point sprite, alpha test, flat shading.
- `find_ffp_frag_shader()`, `add_ffp_frag_shader()`, `wined3d_ffp_frag_program_key_compare()`: red-black tree lookup/insert and key compare (`memcmp`) for shader cache entries.
- FFP vertex shader keying:
- `wined3d_ffp_get_vs_settings()`: derives transformed/untransformed path settings, vertex blending, lighting/material sources, texcoord/texgen state, light-type counts, fog mode, flat shading, swizzle map.
- `wined3d_ffp_vertex_program_key_compare()`: key comparator for VS cache.
- Math and transforms:
- `multiply_matrix()`: manual 4x4 multiply.
- `invert_matrix()`: full 4x4 Gauss-Jordan inversion.
- `invert_matrix_3d()`: 3x3 inverse for legacy lighting path.
- `compute_normal_matrix()`: inverse-transpose-style extraction from modelview (legacy uses 3x3 inversion).
- Debug/support utilities:
- `wined3d_debug_location()`, `wined3d_debug_feature_level()`, `wined3d_ftoa()`, `wined3d_release_dc()`, `wined3d_clip_blit()`, uniform/texture unit range helpers, `wined3d_array_reserve()`.
- Allocator subsystem:
- `wined3d_allocator_*` functions implement chunked buddy allocation with block split/merge, pool-per-memory-type organization, and reusable block metadata nodes.

**Dependencies visible in this chunk**
- Vulkan type: `VkClearColorValue`.
- Win32 APIs/types: `HWND`, `HDC`, `ReleaseDC`, `WindowFromDC`, `GetLastError`, `RECT`, `IntersectRect`, `IsRectEmpty`.
- Internal Wine/Wined3d infra:
- format metadata (`struct wined3d_format`, `WINED3D_FORMAT_ATTR_*`, offsets/sizes, `wined3d_mask_from_size()`).
- shader/state structs (`wined3d_state`, texture stages, render states, extra args).
- tree/list utilities (`wine_rb_*`, `list_*`, `LIST_FOR_EACH_ENTRY`).
- debug/logging macros (`TRACE`, `ERR`, `WARN`, `FIXME`), helper printers.
- allocator constants (`WINED3D_ALLOCATOR_CHUNK_SIZE`, block-size/order constants).

**Integration role**
- This is glue code between API-facing state and low-level backend contracts:
- format converters feed clears/uploads and color-key operations.
- FFP settings functions generate canonical cache keys so backend shader generators can reuse compiled programs.
- range helpers map per-shader resources into global GL limits.
- allocator provides suballocation for backend memory chunks, likely used by resource/buffer/image management paths.

**Risks and edge cases**
- `wined3d_format_convert_from_float()` explicitly does not support some formats (e.g., note about `D32_FLOAT_S8X24_UINT`), and assumes components do not cross 32-bit boundaries.
- Several key comparisons use raw `memcmp` on structs; this is safe only if padding is consistently initialized (code appears to zero/set padding, but this is fragile).
- `wined3d_clip_blit()` divides by source/destination span; zero-width/height rectangles may create divide-by-zero risk if callers do not prevalidate.
- `compute_normal_matrix()` ignores inversion failure return; comment indicates intentional legacy behavior for singular matrices, but behavior on newer D3D versions is acknowledged as inconsistent.
- Allocator split path can partially fail (`left/right` block allocations), logs errors, and returns current block; worth checking caller expectations for fragmentation/failure handling.
- Depth-to-pixelformat mapping has compatibility-driven choices (24/32 both map to `B8G8R8X8`), which may surprise generic consumers but is intentional for app compatibility.

**Study notes**
- If tracing rendering correctness issues, inspect `wined3d_ffp_get_fs_settings()` and `wined3d_ffp_get_vs_settings()` first; they define shader cache identity and many behavior toggles.
- For color/depth pack mismatch bugs, step through `wined3d_format_convert_from_float()` by `format_id` path before backend upload code.
- For memory fragmentation/leak investigations, follow allocator lifecycle: `allocator_init` -> `allocate`/`block_free` -> `chunk_cleanup`/`allocator_cleanup`.
- Debug helpers (`wined3d_debug_location`, `wined3d_ftoa`) are useful when log output appears inconsistent across runtimes/locales.
