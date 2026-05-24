# Research: sources/graphics/mesa/src/gallium/drivers/vc4/vc4_tiling_lt.c

Source group: `group-021157-0441137e5ec4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_state.c`
- **Purpose:** Implements Gallium `pipe_context` state object lifecycle and state setters for VC4 (blend/rasterizer/ZSA/vertex/sampler/framebuffer/constbuf), then wires them in `vc4_state_init`.
- **Important symbols/config:** `vc4_state_init`, `vc4_create_rasterizer_state`, `vc4_create_depth_stencil_alpha_state`, `vc4_create_sampler_view`, `vc4_set_constant_buffer`, `vc4_set_framebuffer_state`; heavy use of `vc4->dirty` flags (`VC4_DIRTY_*`) to trigger re-emit/validation.
- **Hardware-facing details:** Builds packed V3D 2.1 packets (`V3D21_*_pack`), rasterizer config bits (`VC4_CONFIG_BITS_*`), stencil uniform words (`tlb_stencil_setup_*`), sampler words (`texture_p0/p1`), and tile raster order submission flags.
- **Dependencies:** Gallium `pipe_*` state structs/APIs, Mesa util helpers (`util_copy_*`, `util_set_vertex_buffers_mask`, `float_to_ubyte`), VC4 resource/context types, VC4 format codes/config bit macros.
- **Integration role:** Central bridge from generic Gallium state changes into VC4-specific cached state + dirty tracking; consumed later by command list emit and shader-uniform generation.
- **Risks/edge cases:** Assumes single viewport/scissor/sampler-view range usage (`assert(start == 0)` paths), aborts on unknown shader stage/wrap mode, sampler view shadow-texture path is complex and format-sensitive, framebuffer width rewrite for mip levels assumes compatible slice layout.
- **Study notes:** Trace how each `VC4_DIRTY_*` bit is consumed in draw/emit code; confirm sampler shadow-copy invalidation logic (`rsc->writes`) and UBO index-1 size special-case (`VC4_DIRTY_UBO_1_SIZE`).

### `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_tiling.c`
- **Purpose:** Implements CPU-side load/store for VC4 tiled textures, especially T-tiling (4k tile/subtile addressing) and dispatch between LT vs T formats.
- **Important symbols/config:** `vc4_size_is_lt`, `t_utile_address`, `vc4_t_image_helper`, `vc4_load_tiled_image`, `vc4_store_tiled_image`; `odd_stile_map`/`even_stile_map` encode subtile ordering.
- **Layout model:** Converts a box transfer into subtile-sized LT operations; T format addressing flips tile traversal on odd tile rows and remaps subtile indices.
- **Dependencies:** `vc4_tiling.h` utile geometry + LT helpers, `pipe_box`, VC4 tiling format enums/constants (`VC4_TILING_FORMAT_LT/T`), util math macros (`align`, `MIN2`).
- **Integration role:** Shared path for texture/resource transfer and staging when CPU must read/write GPU tiled memory.
- **Risks/edge cases:** Strong reliance on asserts (stride/alignment/format assumptions), pointer arithmetic on `void *` (compiler-extension dependent style), correctness tightly coupled to exact tile math.
- **Study notes:** Validate with odd/even tile-row examples and partial-box cases; compare with hardware sampler expectations to ensure mip-level addressing consistency.

### `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_tiling.h`
- **Purpose:** Public tiling API and inline geometry/dispatch helpers for VC4 utile/LT/T image transfers.
- **Important symbols/config:** `vc4_utile_width`, `vc4_utile_height`, `vc4_load_lt_image`, `vc4_store_lt_image`, `vc4_load_tiled_image`, `vc4_store_tiled_image`; runtime NEON selection guarded by `DETECT_ARCH_ARM` + `has_neon`.
- **Dependencies:** CPU feature detection (`util_get_cpu_caps`), architecture macros, utility macros (`UNREACHABLE`), forward use of `struct pipe_box`.
- **Integration role:** Single include contract used by tiling implementations/callers to choose optimized vs base LT copy paths.
- **Risks/edge cases:** Unsupported `cpp` hits `UNREACHABLE`; non-ARM builds always use base path; correctness depends on call-site passing valid `cpp` and box/stride semantics.
- **Study notes:** Keep this header aligned with `vc4_tiling_lt.c` symbol naming (`*_base`/`*_neon`) and any new cpp formats.

### `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_tiling_lt.c`
- **Purpose:** LT-tiling load/store implementation compiled into base or NEON-suffixed variants via `NEON_TAG`.
- **Important symbols/config:** `swizzle_lt_x`, `swizzle_lt_y`, `vc4_lt_image_aligned`, `vc4_lt_image_unaligned`, `vc4_lt_image_helper`, `NEON_TAG(vc4_load_lt_image)`, `NEON_TAG(vc4_store_lt_image)`.
- **Algorithm notes:** Fast path processes utile-aligned boxes with `v3d_load_utile`/`v3d_store_utile`; slow path does per-pixel memcpy using bit-swizzled address progression for unaligned rectangles.
- **Dependencies:** `v3d_cpu_tiling.h` utile primitives, `vc4_tiling.h` utile dimensions, `pipe_box`, standard `memcpy`.
- **Integration role:** Core LT transfer backend called by header dispatch and by T-format helper decomposition in `vc4_tiling.c`.
- **Risks/edge cases:** Swizzle math is brittle and format-dependent (`cpp` cases 1/2/4/8 only); unaligned path is correctness-critical and may be slower due to per-pixel loop; relies on non-overlapping x/y masks invariant.
- **Study notes:** Best debug points are `offs_x0/offs_y` progression and wrap behavior (`if (!offs_y) offs_x0 += incr_y`), especially for NPOT and sub-utile boxes.

### `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_uniforms.c`
- **Purpose:** Materializes compiled shader uniform streams into VC4 command list memory, including relocations, texture config words, blend/stencil constants, and UBO addresses.
- **Important symbols/config:** `vc4_write_uniforms`, `vc4_set_shader_uniform_dirty_flags`, texture writers (`write_texture_p0/p1/p2`, `write_texture_border_color`), `get_texrect_scale`; switch over `enum quniform_contents`.
- **Data flow:** Uses shader uniform metadata (`shader->uniforms.contents/data`) to pull values from constant buffers, context state, texture/sampler state, and resource BO relocations; writes into `job->uniforms`.
- **Dependencies:** VC4 CL emit helpers (`cl_aligned_*`, `cl_reloc`, `cl_start_shader_reloc`), upload manager (`u_upload_data_ref`), format/sRGB/packing utils, VC4 QIR uniform enums.
- **Integration role:** Final uniform encoding stage between QIR compilation metadata and per-draw GPU command submission; dirty-bit mapping drives state re-upload decisions.
- **Risks/edge cases:** Assumes required state objects/buffers are bound for referenced uniforms, border-color packing is format-path sensitive, UBO0 may trigger shadow upload from CPU memory, placeholder uniform address (`0xd0d0d0d0`) depends on kernel patching contract.
- **Study notes:** Cross-check `QUNIFORM_*` producers in QIR with this switch for completeness; verify dirty-flag mapping coverage whenever adding new uniform contents.

