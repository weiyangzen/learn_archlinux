# Research: sources/graphics/mesa/src/gallium/drivers/softpipe/sp_tex_tile_cache.c

Source group: `group-021139-da50945250f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/softpipe/sp_tex_tile_cache.c`

- **Purpose**: Read-only texture tile cache for sampling paths in softpipe. Caches `TEX_TILE_SIZE x TEX_TILE_SIZE` blocks converted to RGBA floats.
- **Important symbols/config**:
  - `sp_create_tex_tile_cache` / `sp_destroy_tex_tile_cache`
  - `sp_tex_tile_cache_set_sampler_view` (rebind/invalidate on texture/format/swizzle change)
  - `sp_tex_tile_cache_validate_texture` (manual full invalidation)
  - `tex_cache_pos()` direct-map hash: `(x + y*9 + z + level*7) % NUM_TEX_TILE_ENTRIES`
  - `sp_find_cached_tile_tex` (map level/layer, fetch tile via `pipe_get_tile_rgba`)
- **Dependencies**: Gallium map/unmap APIs (`pipe_texture_map`, `texture_unmap`), util helpers (`u_minify`), tile helpers (`pipe_get_tile_rgba`), `pipe_sampler_view`.
- **Integration role**: Sampling-side cache layer between shader/texture fetch logic and `pipe_transfer`; avoids repeated conversion/fetch for nearby texels.
- **Risks**:
  - Very small direct-mapped cache (`16` entries) can thrash on non-local access patterns.
  - Correctness depends on external invalidation (`set_sampler_view`/`validate_texture`); no explicit timestamp check here.
  - `tex_tile_address(..., face, ...)` caller-facing API includes `face`, but this path ignores it (z/layer handling must stay consistent elsewhere).
- **Study notes**: Trace callsites of `sp_tex_tile_cache_validate_texture` and `sp_tex_tile_cache_set_sampler_view` to confirm stale-read prevention on texture writes/rebinds.

## FILE: `sources/graphics/mesa/src/gallium/drivers/softpipe/sp_tex_tile_cache.h`

- **Purpose**: Public definitions/API for texture tile cache objects.
- **Important symbols/config**:
  - Tile size: `TEX_TILE_SIZE_LOG2=5` => `TEX_TILE_SIZE=32`
  - Address packing: `union tex_tile_address` (`x/y/z/level/invalid` + `uint64_t value` fast compare)
  - Cache geometry: `NUM_TEX_TILE_ENTRIES=16`
  - Core structs: `softpipe_tex_cached_tile`, `softpipe_tex_tile_cache`
  - Fast path: `sp_get_cached_tile_tex` checks `last_tile` before full lookup.
- **Dependencies**: `sp_limits.h` (bit sizing), Gallium types (`pipe_context`, `pipe_resource`, `pipe_transfer`, `pipe_sampler_view`).
- **Integration role**: Contract between sampler code and cache implementation; also stores view state (`format`, swizzles) used for compatibility checks.
- **Risks**:
  - Bitfield sizing assumptions are architecture/compiler-sensitive (though common in Mesa).
  - `face` argument in inline `tex_tile_address` is unused, easy source of confusion.
- **Study notes**: Compare with `sp_tile_cache.h` to understand read-only texture cache vs render-target cache design differences.

## FILE: `sources/graphics/mesa/src/gallium/drivers/softpipe/sp_texture.c`

- **Purpose**: Core softpipe resource/texture implementation: layout/allocation, transfer map/unmap, winsys display-target interop, and callback wiring.
- **Important symbols/config**:
  - Allocation/layout: `softpipe_resource_layout`, `softpipe_displaytarget_layout`
  - Create/destroy/import/export: `softpipe_resource_create[_front]`, `softpipe_resource_destroy`, `softpipe_resource_from_handle`, `softpipe_resource_get_handle`
  - Mapping: `softpipe_transfer_map`, `softpipe_transfer_unmap`
  - Offset helper: `softpipe_get_tex_image_offset`
  - Init hooks: `softpipe_init_texture_funcs`, `softpipe_init_screen_texture_funcs`
- **Dependencies**: Gallium util modules (`u_format`, `u_transfer`, `u_surface`, `u_math`), softpipe flush path (`softpipe_flush_resource`), winsys displaytarget API.
- **Integration role**: Backend plumbing for all CPU-side resource access in softpipe; tile caches rely on these map/unmap callbacks.
- **Risks**:
  - Transfer map may flush unless `PIPE_MAP_UNSYNCHRONIZED`; performance/correctness depends on caller flags.
  - `timestamp++` on write in unmap is the dirty marker, but consumers must actually consult it.
  - Size checks rely on `SP_MAX_TEXTURE_SIZE`; large/odd formats depend on accurate stride/block math.
- **Study notes**: Follow readers of `softpipe_resource.timestamp` to verify full cache invalidation pipeline from writes to sampling/render caches.

## FILE: `sources/graphics/mesa/src/gallium/drivers/softpipe/sp_texture.h`

- **Purpose**: Softpipe-specific resource/transfer structs and helpers.
- **Important symbols/config**:
  - `struct softpipe_resource`: per-mip `level_offset`, `stride`, `img_stride`, `dt`, `data`, `pot`, `userBuffer`, `timestamp`
  - `struct softpipe_transfer`: `pipe_transfer` + byte `offset`
  - Helpers: `softpipe_resource()`, `softpipe_transfer()`, `softpipe_resource_data()`
- **Dependencies**: Gallium `pipe/p_state.h`, softpipe limits (`sp_limits.h`), winsys displaytarget type via forward usage.
- **Integration role**: Common data model shared by resource allocation, transfer code, and higher-level caches.
- **Risks**:
  - `softpipe_resource_data()` bypasses map/unmap synchronization model; safe only when caller guarantees ordering and non-displaytarget resource.
- **Study notes**: Track direct users of `softpipe_resource_data()`; these are potential sync hotspots.

## FILE: `sources/graphics/mesa/src/gallium/drivers/softpipe/sp_tile_cache.c`

- **Purpose**: Render-target tile cache (read/write) with deferred clear optimization.
- **Important symbols/config**:
  - Cache hash: `CACHE_POS(x,y,l) = ((x) + (y)*5 + (l)*10) % NUM_ENTRIES`
  - Lifecycle: `sp_create_tile_cache`, `sp_destroy_tile_cache`, `sp_tile_cache_set_surface`
  - Read/write tile path: `sp_find_cached_tile`, `sp_flush_tile`, `sp_flush_tile_cache`
  - Clear optimization: `sp_tile_cache_clear`, `sp_tile_cache_flush_clear`, clear bitvec helpers
  - OOM fallback: `sp_alloc_tile` can steal/flush an existing tile.
- **Dependencies**: Gallium transfer map/unmap, `pipe_get_tile_*` / `pipe_put_tile_*`, format helpers for color vs depth/stencil behavior.
- **Integration role**: Central software rasterization staging cache for color/depth/stencil surfaces; amortizes memory accesses and supports lazy full-surface clears.
- **Risks**:
  - Direct-mapped, small cache (`NUM_ENTRIES=50`) can thrash badly.
  - Uses `PIPE_MAP_UNSYNCHRONIZED` when mapping surface layers; correctness assumes external ordering guarantees.
  - Deferred clear materialization (`flush_clear`) can cause large burst writes at flush time.
- **Study notes**: Inspect where `sp_tile_cache_clear` is called (clear commands) to understand when clear flags are consumed vs forced to memory.

## FILE: `sources/graphics/mesa/src/gallium/drivers/softpipe/sp_tile_cache.h`

- **Purpose**: Public definitions/API for render-target tile cache.
- **Important symbols/config**:
  - Tile size: `TILE_SIZE_LOG2=6` => `TILE_SIZE=64`
  - Address packing: `union tile_address` (`x/y/invalid/layer`) in 32-bit value
  - Cache size: `NUM_ENTRIES=50`
  - Tile payload union supports float color, integer color, depth/stencil raw forms
  - Fast path: `sp_get_cached_tile` compares with `last_tile_addr`
- **Dependencies**: `sp_texture.h` and Gallium surface/transfer types.
- **Integration role**: Shared cache interface for raster ops writing render targets/depth buffers.
- **Risks**:
  - `layer` is 8-bit in address packing; extreme layer counts would not fit this encoding.
  - Fixed MAX-dimension clear-bit strategy (implemented in `.c`) couples behavior to compile-time limits.
- **Study notes**: Compare this cache’s writeback semantics with texture cache’s read-only semantics to understand softpipe’s full memory flow.

