# Research: sources/gaming/wine/dlls/wined3d/stateblock.c

Source group: `group-019735-f5bae5fbe82e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/wined3d/stateblock.c`

**Purpose**
- Implements `wined3d` state capture/record/apply lifecycle for D3D-like device state.
- Tracks *what changed* via compact bitmasks/flags, then applies only affected state to device/context.
- Bridges legacy fixed-function pipeline (FFP) semantics into modern shader/push-constant/state-object updates.

**Important symbols / configuration**
- `struct wined3d_saved_states`: central dirty-state bitmap/flags (`renderState`, `transform`, `textureState`, `samplerState`, shader constants, lights, FFP-derived invalidation flags).
- `struct wined3d_stateblock`: stateblock object with refcount, type (`WINED3D_SBT_*`), captured state, and precomputed contained state arrays.
- State category tables: `pixel_states_render[]`, `vertex_states_render[]`, etc. define which states belong to pixel/vertex/all blocks.
- Core flows:
  - Capture: `wined3d_stateblock_capture()`
  - Logical apply to stateblock: `wined3d_stateblock_apply()`
  - Hardware/context apply: `wined3d_device_apply_stateblock()`
- Initialization/defaults:
  - `init_default_render_states()`, `init_default_texture_state()`, `init_default_sampler_states()`
  - `wined3d_stateblock_invalidate_initial_states()` seeds non-default CS-side invalidations.
- Light handling:
  - RB-tree lookup/store (`wined3d_light_state_get_light()`, `wined3d_light_state_set_light()`)
  - enable/disable semantics tolerate over-cap active lights (Windows-compatible behavior note).

**Dependencies**
- Internal infra from `wined3d_private.h`: rb-tree/list, bit utilities, matrix math, shader/state objects, device context emit/push APIs.
- Adapter capability limits (`d3d_info->limits.*`) shape valid constant ranges, light counts, clip planes, etc.
- Shader backend mode (`ffp_hlsl`, push constants availability) changes apply path.

**Integration role**
- Sits between high-level API state mutations (`wined3d_stateblock_set_*`) and backend command stream/context state.
- Central place where discrete D3D render states are collapsed into cached GPU objects:
  - blend, depth-stencil, rasterizer, sampler.
- Generates FFP constants/extra args and chooses synthesized FFP shaders when programmable shaders are absent.

**Risks / sharp edges**
- High coupling between dirty flags and apply-side consumers; missing flag updates can cause silent stale state.
- Heavy refcount choreography for buffers/textures/shaders/declarations; leak/UAF risk if paths diverge.
- Many `FIXME`/partial-support render states; behavior parity gaps remain for niche legacy paths.
- Clip-plane/view-matrix compensation and RHW projection rewrite are mathematically sensitive.
- Special-case capture behavior (`store_stream_offset`) and light-list mutation ordering can be regression-prone.

**Study notes**
- Trace one state end-to-end: `set_*` → dirty flag(s) → `wined3d_device_apply_stateblock()` branch.
- Compare `wined3d_stateblock_apply()` vs `wined3d_device_apply_stateblock()` to separate logical state replay from backend realization.
- Focus review on FFP invalidation flags (`ffp_*`, `extra_*`, `*_constants`) and when they trigger shader re-selection vs constant-only updates.

---

## `sources/gaming/wine/dlls/wined3d/surface.c`

**Purpose**
- Implements CPU-side surface/texture operations: blits, clears, format conversion, and framebuffer readback.
- Provides CPU blitter backend (`wined3d_cpu_blitter_create`) and utility conversion routines for unsupported GPU paths.

**Important symbols / configuration**
- Format conversion:
  - `struct d3dfmt_converter_desc`, `converters[]`, `find_converter()`
  - `surface_convert_format()` creates scratch texture and converts via CPU or upload path.
- CPU blit core:
  - `surface_cpu_blt()` handles copy/stretch/FX/colorkey/compressed paths.
  - `surface_cpu_blt_compressed()` handles block-compressed copies and limited vertical mirror cases (DXT1/2/3).
- Readback:
  - `texture2d_read_from_framebuffer()` uses `glReadPixels` + row-flip logic.
- Routing/orchestration:
  - `texture2d_blt()` chooses GPU blitter vs CPU fallback/upload/download/present shortcut.
- Clear path:
  - `cpu_blitter_clear_texture()`, `cpu_blitter_clear_rtv()`, `cpu_blitter_clear()`.

**Dependencies**
- `wined3d_private.h`, `wined3d_gl.h`, GL context/FBO/BO mapping APIs.
- Texture location model (`WINED3D_LOCATION_*`), map/draw binding, and subresource location validity/invalidation rules.
- Format metadata (`block_width`, `attrs`, fixups, conversion callbacks, typeless relations).

**Integration role**
- Acts as fallback and glue when direct GPU blits are unavailable/unsuitable (complex flags, certain conversions, CPU-resident data).
- Maintains resource location coherence while mapping/unmapping and after upload/download/resolve-style operations.
- Supports legacy app behaviors (front/backbuffer blit patterns, colorkey/FX flags) via software paths.

**Risks / sharp edges**
- Significant `E_NOTIMPL`/`FIXME` coverage for complex flags, some compressed ops, and special filters.
- CPU fallback can be expensive (full-surface temp buffers, format conversion passes, readback flips).
- Correctness depends on subtle overlap handling and pitch/block math.
- 24bpp colorkey branch is complex and easy to regress; condition logic deserves targeted tests.
- GL readback path includes context switching and buffer mapping assumptions that can be driver-sensitive.

**Study notes**
- Start from `texture2d_blt()` decision tree; map each branch to location transitions.
- Validate conversion coverage via `converters[]` and fallback conditions in `surface_convert_format()`.
- For bugs/perf issues, inspect when code falls into CPU path (`flags`, scale/convert/resolve, resource access/location).

