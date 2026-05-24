# Research: sources/graphics/wlroots/render/pixman/pixel_format.c

Source group: `group-022305-fc5be45e82b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/graphics/wlroots/render/pixman/meson.build](/home/sansha/Github/learn_archlinux/sources/graphics/wlroots/render/pixman/meson.build)
- Purpose: Wires the Pixman backend into wlroots build graph.
- Important symbols/configuration: Declares `pixman-1` dependency with minimum `>=0.46.0`; appends it to `wlr_deps`; registers `pass.c`, `pixel_format.c`, `renderer.c` into `wlr_files`.
- Dependencies: Meson dependency resolution for `pixman-1`.
- Integration role: Build-time gate and source registration for the software renderer path.
- Risks: Version floor can break builds on older distros; no optional fallback here.
- Study notes: This file is purely composition metadata; behavior lives entirely in the three C units.

### [sources/graphics/wlroots/render/pixman/pass.c](/home/sansha/Github/learn_archlinux/sources/graphics/wlroots/render/pixman/pass.c)
- Purpose: Implements Pixman render-pass operations (`submit`, textured draws, solid-rect draws) against a mapped `wlr_buffer`.
- Important symbols/configuration: `render_pass_impl`; `begin_pixman_render_pass`; `render_pass_add_texture`; `render_pass_add_rect`; blend mapping via `get_pixman_blending` (`PREMULTIPLIED->OVER`, `NONE->SRC`).
- Dependencies: wlroots render-pass API, wl_buffer data access/locking, Pixman compositing/transform/filter APIs, Wayland transform enums.
- Integration role: Per-pass executor used by renderer’s `.begin_buffer_pass`; applies clip, source/destination box logic, transform/flip/scale, optional alpha mask, then composites into target image.
- Risks: Uses `assert`/`abort` for invariants (hard failure on misuse); transform math is subtle and easy to regress; `roundf` box conversion may introduce edge rounding artifacts; path that cannot begin source data access returns early without explicit error propagation.
- Study notes: Critical comment explains Pixman transform direction (coordinate-system-oriented, “read backwards” mental model); crop-before-transform behavior differs from `wp_viewporter`, with wlroots handling compatibility elsewhere.

### [sources/graphics/wlroots/render/pixman/pixel_format.c](/home/sansha/Github/learn_archlinux/sources/graphics/wlroots/render/pixman/pixel_format.c)
- Purpose: Central DRM FourCC <-> Pixman format translation table and lookup helpers.
- Important symbols/configuration: Static `formats[]` table; endian-conditional entries (`WLR_BIG_ENDIAN`/`WLR_LITTLE_ENDIAN`); helpers `get_pixman_format_from_drm`, `get_drm_format_from_pixman`, `get_pixman_drm_formats`.
- Dependencies: `drm_fourcc.h`, Pixman format codes, wlroots logging.
- Integration role: Shared format authority used by renderer/texture/buffer setup and readback paths.
- Risks: Unsupported formats degrade to logged error + sentinel (`0` or `DRM_FORMAT_INVALID`); little-endian-only multi-byte component formats can limit portability; reverse lookup assumes table uniqueness.
- Study notes: `get_pixman_drm_formats` rebuilds a static array each call; adequate for current single-threaded-style usage but worth remembering for concurrency assumptions.

### [sources/graphics/wlroots/render/pixman/renderer.c](/home/sansha/Github/learn_archlinux/sources/graphics/wlroots/render/pixman/renderer.c)
- Purpose: Implements the Pixman `wlr_renderer` backend, including renderer lifecycle, buffer tracking, texture creation/readback, and render-pass entry.
- Important symbols/configuration: `renderer_impl`; `texture_impl`; `wlr_pixman_renderer_create`; `begin_pixman_data_ptr_access`; `create_buffer`/`destroy_buffer`; `.begin_buffer_pass = pixman_begin_buffer_pass`; renderer feature flag `output_color_transform=false`; capability `WLR_BUFFER_CAP_DATA_PTR`.
- Dependencies: wlroots renderer/texture/buffer interfaces, Pixman images/composite APIs, DRM format helpers, Wayland `wl_list`/signals/listeners.
- Integration role: CPU/software rendering backend that operates on mappable buffer memory; manages cached `wlr_pixman_buffer` wrappers and texture objects linked to renderer-owned lists.
- Risks: Linear lookup for buffers/textures (`wl_list_for_each`) may scale poorly with many resources; several code paths ignore optional parameters (`options` in buffer pass currently unused); robustness depends on strict data-access lock/unlock pairing; asserts in format path can terminate on unexpected format mismatch.
- Study notes: `begin_pixman_data_ptr_access` handles dynamic data-pointer changes (e.g., resized shm pool) by recreating Pixman images, which is a key correctness detail for client-backed buffers.

