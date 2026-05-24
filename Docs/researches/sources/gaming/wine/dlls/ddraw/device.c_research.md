# Research: sources/gaming/wine/dlls/ddraw/device.c

Source group: `group-018723-30858126e2f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/ddraw/device.c`

### Purpose
Implements Wine’s `IDirect3DDevice` compatibility layer for Direct3D versions 1, 2, 3, and 7 on top of WineD3D.  
It translates legacy DDraw/D3D APIs, state models, and handle-based objects into WineD3D stateblocks, resources, and draw calls while preserving legacy app behaviors.

### Important symbols / configuration
- `struct d3d_device` is the core per-device state holder (interfaces, stateblocks, handles, render target/depth target, viewport list, streaming buffers, legacy flags).
- COM identity / lifetime:
  - `d3d_device_inner_QueryInterface/AddRef/Release()`
  - Versioned thunks: `d3d_device1/2/3/7_*`
- FPU mode handling:
  - `d3d_fpu_setup()`, `set_fpu_control_word()`
  - Dual vtables: `d3d_device7_fpu_setup_vtbl` vs `d3d_device7_fpu_preserve_vtbl`
  - Selected by `DDSCL_FPUPRESERVE` cooperative flag.
- State translation helpers:
  - `wined3d_render_state_from_ddraw()`
  - `wined3d_transform_state_from_ddraw()`
  - `tss_lookup[]` for texture-stage-state to WineD3D mapping.
- Stateblock flow:
  - Primary state: `device->state`
  - Recording state: `device->recording`
  - Mutations target `device->update_state` (primary or recording).
- Resource / draw path:
  - Streaming uploads via `wined3d_streaming_buffer_*`
  - Draw entrypoints: `DrawPrimitive*`, `DrawIndexedPrimitive*`, `Draw*VB*`, strided packing via `pack_strided_data()`.
- Render target / depth handling:
  - `d3d_device_set_render_target()`
  - `d3d_device_update_depth_stencil()`
  - `d3d_device_sync_rendertarget()` / `d3d_device_sync_surfaces()`.
- Legacy compatibility state:
  - `legacyTextureBlending`, `texture_map_blend`, `fixup_texture_alpha_op()`
  - `legacy_projection`, `legacy_clipspace` for pre-D3D7 projection behavior.

### Dependencies
- Internal ddraw/wined3d glue from `ddraw_private.h`.
- Heavy WineD3D APIs: stateblock, device context draw/clear/blit, format checks, light/material/clip-plane/state validation.
- Handle table utilities: `ddraw_allocate_handle`, `ddraw_get_object`, `ddraw_free_handle`.
- Surface/texture bridge helpers: `ddraw_surface_get_rendertarget_view`, `ddraw_find_decl`, `ddrawformat_from_wined3dformat`, `ddraw_get_d3dcaps`.

### Integration role
This file is the central execution bridge between old D3D app calls and WineD3D rendering. It:
- Exposes all versioned COM device interfaces.
- Normalizes older API variants (v1/v2/v3) onto mostly v7-style internal paths.
- Applies translated state to WineD3D right before draw/clear (`d3d_device_apply_state()`).
- Manages ownership/lifetime of render targets, depth buffers, viewports, stateblocks, texture/matrix/material handles.
- Implements texture format enumeration, transform/state/light/material APIs, and texture load/copy semantics including mip/cubemap rules.

### Risks / edge cases
- Many methods are partial or stubs (`GetStats`, `Pick`, `GetPickRecords`, `SetClipStatus`, etc.); behavior may diverge from native titles expecting full semantics.
- Numerous `FIXME`/`WARN` paths indicate known incomplete mappings (e.g., border color, stipple states, some error causes).
- Mixed legacy behavior intentionally differs by device version (e.g., render target-in-system-memory handling in v2/v3).
- Complex refcount and handle cleanup in `Release()`; leftover handles/stateblocks imply potential leak/ordering bugs in rare app paths.
- Render-target invalid-state preservation is intentionally permissive in places to match native quirks; may hide correctness issues.
- FPU control-word manipulation is arch/compiler-conditional; unsupported platforms only log once and skip preservation.

### Study notes
- Start from `d3d_device_create()` and `d3d_device_init()` to understand initial invariants and version-specific defaults.
- Track `state` vs `update_state` vs `stateblock_state`; this is key for correctness when recording/applying stateblocks.
- Follow one draw path end-to-end (`DrawIndexedPrimitive`): upload buffers -> set declarations/state -> `d3d_device_apply_state()` -> context draw.
- For legacy behavior debugging, inspect:
  - `d3d_device3_SetRenderState()` (`TEXTUREMAPBLEND`, `TEXTUREHANDLE`)
  - `fixup_texture_alpha_op()`
  - projection special-casing in `Set/Get/MultiplyTransform` for v3.
- For resource synchronization issues, inspect `d3d_device_sync_surfaces()` and render-target/depth update functions.


