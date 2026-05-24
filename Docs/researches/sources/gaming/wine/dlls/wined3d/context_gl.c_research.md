# Research: sources/gaming/wine/dlls/wined3d/context_gl.c

Source group: `group-019727-87069a64cecf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/wined3d/context_gl.c`

### Purpose
Core OpenGL context/runtime state manager for `wined3d`. It translates D3D rendering/compute operations into GL context actions, with heavy focus on:
- FBO lifecycle and attachment routing (onscreen/offscreen render targets).
- Context acquisition/switching/teardown across threads and swapchains.
- Draw/compute state application and execution.
- GL resource lifetime helpers (queries, fences, BO mapping/unmapping, deferred frees).
- Compatibility handling across legacy and modern GL extension sets.

### Important symbols and configuration
- Constants:
  - `WINED3D_MAX_FBO_ENTRIES` (FBO cache size cap, LRU-like reuse).
  - `WINED3D_ALL_LAYERS` (attach all texture layers when supported).
- TLS:
  - `wined3d_context_tls_idx`, `wined3d_context_gl_get_current()`, `wined3d_context_gl_set_current()`.
- FBO key/cache path:
  - `wined3d_context_gl_generate_fbo_key()`
  - `wined3d_context_gl_find_fbo_entry()`
  - `wined3d_context_gl_apply_fbo_state()`
- Draw-buffer mask model:
  - `context_generate_rt_mask*()`, `wined3d_context_gl_apply_draw_buffers()`.
- Context creation/setup:
  - `context_choose_pixel_format()`, `wined3d_context_gl_create_wgl_ctx()`, `wined3d_context_gl_init()`.
- Sync/query pools:
  - alloc/free helpers for occlusion, timestamp, SO/pipeline stats queries, fences.
- BO memory path:
  - persistent/coherent map logic in `wined3d_bo_gl_map()` / `wined3d_bo_gl_unmap()`.
  - retired block reclamation via command fences (`submitted.fences`, `retired_blocks`).
- Extension-gated behavior:
  - FBO attach APIs (`glFramebufferTexture`, `...Layer`), `ARB_SYNC`, `ARB_DRAW_INDIRECT`, `ARB_COMPUTE_SHADER`,
    `ARB_TEXTURE_BARRIER`, `ARB_FRAMEBUFFER_NO_ATTACHMENTS`, `ARB_INSTANCED_ARRAYS`, etc.
- Debugging:
  - `wined3d_check_gl_call()`, `wined3d_debug_callback()`, debug output filtering.

### Dependencies
- Internal Wine/wined3d subsystems:
  - `wined3d_private.h`, `wined3d_gl.h`, adapter/device/swapchain/texture/view/buffer abstractions.
  - State invalidation + state table apply functions (`context_invalidate_state`, `state_table[state_id].apply`).
  - Shader backend hooks (`shader_apply_draw_state`, `shader_apply_compute_state`, disable paths).
- Platform/GL:
  - WGL APIs (`wglMakeCurrent`, `wglCreateContextAttribsARB`, pixel format APIs).
  - OpenGL core + extension entrypoints via `gl_info->gl_ops`, `GL_EXTCALL`.
- Synchronization/lists/util:
  - Wine list macros, array growth (`wined3d_array_reserve`), bit scanning/masks, TLS.

### Integration role
This file is the execution bridge between high-level D3D state and actual GL commands:
- `context_acquire()`/`context_release()` route all draw/compute/blit/clear work through here.
- Framebuffer and render target binding decisions are centralized here before shader backend draw.
- Resource loading and hazard handling (e.g., attached RT sampled as texture with texture barrier) are coordinated here.
- Compute and graphics pipelines are kept coherent by explicit barriers and FBO unbind/invalidate steps.
- Deferred destruction and fence-based reclamation tie GPU completion to memory/resource lifetime.

### Risks and sharp edges
- Extension variability creates many fallback branches; incomplete paths emit `FIXME` and may degrade behavior.
- FBO correctness depends on key generation + attachment flags; subtle mismatches can cause incomplete FBOs.
- Context switching across threads/destruction is delicate; delayed destroy and TLS current-context handling are critical.
- Pixel format mismatch/fallback-to-backup-DC can mask underlying window/DC issues and produce perf/compat penalties.
- Persistent mapping + NOOVERWRITE/DISCARD logic is complex; sync mistakes risk stalls or undefined behavior.
- Emulation paths (instancing without `ARB_INSTANCED_ARRAYS`, legacy immediate-mode attribute updates) are fragile/perf-costly.
- Sampling from currently attached render targets relies on texture barrier support; without it draws may be skipped.

### Study notes
- Read in this order for comprehension:
  1. Context lifecycle (`*_init`, `*_acquire`, `*_set_current`, `*_release`, `*_destroy`, `*_cleanup`).
  2. FBO cache/key/apply pipeline (`generate/find/create/reuse/apply`).
  3. Draw/compute application (`context_apply_draw_state`, `wined3d_context_gl_apply_compute_state`, `draw_primitive`, `dispatch_compute`).
  4. BO/fence retirement flow (`submit/wait/poll/cleanup_resources`).
- Track feature gates by searching `gl_info->supported[...]` to understand capability-dependent behavior.
- Use debug channels (`d3d`, `d3d_perf`, `d3d_sync`) plus `wined3d_context_gl_check_fbo_status()` output when investigating rendering issues.

