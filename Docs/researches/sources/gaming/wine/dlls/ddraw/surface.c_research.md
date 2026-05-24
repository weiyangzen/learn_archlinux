# Research: sources/gaming/wine/dlls/ddraw/surface.c

Source group: `group-018725-1a15349b4799`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/ddraw/surface.c`

### Purpose
Implements Wine’s `IDirectDrawSurface` stack (v1/2/3/4/7), `IDirectDrawGammaControl`, and legacy `IDirect3DTexture(1/2)` on top of `wined3d` textures/views. It is the central compatibility layer for DirectDraw surface lifecycle, memory mapping, blits/flips, palette/color key handling, and frontbuffer/GDI synchronization.

### Important symbols / configuration
- **Core state/loss helpers**
  - `ddraw_surface_is_lost()`, `ddraw_gdi_is_front()`, `ddraw_surface_update_frontbuffer()`.
- **COM interface fan-out**
  - Versioned `QueryInterface/AddRef/Release` wrappers route to common logic (`ddraw_surface7_*` + adapters for older interfaces).
  - Writable vtables (`ddraw_surface{1,2,3,4,7}_vtbl`) for compatibility with wrappers/hooks.
- **Lifetime model**
  - Per-interface refs: `ref1/ref2/ref3/ref4/ref7`, plus `gamma_count`.
  - Shared physical lifetime via `iface_count` (`ddraw_surface_add_iface()`, `ddraw_surface_release_iface()`, `ddraw_surface_cleanup()`).
- **Surface operations**
  - Lock/unlock: `surface_lock()`, `ddraw_surface1_Unlock()` (hotpatch path used intentionally for FRAPS compatibility).
  - Blit/flip: `ddraw_surface1_Blt()`, `ddraw_surface1_BltFast()`, `ddraw_surface1_Flip()`, clipping path `ddraw_surface_blt_clipped()`.
  - Attachment graph: `complex_array[]`, `next_attached`, `first_attached`, with add/delete/enumeration APIs.
- **State features**
  - Palette: `ddraw_surface_set_palette()`.
  - Color keys: `ddraw_surface_set_color_key()`, sync to wined3d textures.
  - Private data store: `Set/Get/FreePrivateData`.
  - Clipper, overlay position/update calls, gamma ramp APIs.
- **Creation/destruction**
  - `ddraw_surface_create()` validates DDS caps/flags and builds chains (flip/mipmap/cubemap/backbuffers).
  - `ddraw_texture_init()` + `wined3d_resource_desc_from_ddraw()` map DDS semantics to wined3d resource descriptors.
  - Parent callbacks: `ddraw_surface_wined3d_parent_ops`, `ddraw_texture_wined3d_parent_ops`, `ddraw_view_wined3d_parent_ops`.

### Dependencies
- Internal: `ddraw_private.h`, `struct ddraw`, `struct ddraw_texture`, `struct d3d_device`, handle allocator, lost-surface/update helpers.
- External runtime/APIs:
  - `wined3d` device/context/texture/RTV/swapchain/private-store APIs.
  - Win32 GDI/windowing (`GetDC`, `BitBlt`, `RedrawWindow`, foreground window checks).
  - COM GUID/interface conventions across DirectDraw/Direct3D generations.

### Integration role
This file is the high-friction compatibility boundary between old DirectDraw app expectations and modern rendering internals. It translates API version quirks, app/workaround behavior (e.g., FRAPS hooks, writable vtables), and legacy attachment/flip semantics into `wined3d` operations.

### Risks / fragility
- **Refcount/ownership complexity:** dual-level ref model + attachment graph makes teardown bugs easy.
- **Behavioral emulation edge cases:** frontbuffer/GDI/exclusive-mode logic is historically nuanced and app-sensitive.
- **Partial/stubbed features:** several overlay/ROP paths are unsupported or loosely implemented.
- **Threading sensitivity:** relies heavily on `wined3d_mutex_lock`; mistakes around lock boundaries can create race issues.
- **`SetSurfaceDesc()` recreation path:** texture replacement, parent rebinding, RTV replacement, and state sync are error-prone.

### Study notes
- Read in this order for fastest understanding:
  1. `ddraw_surface_create()` / `ddraw_texture_init()` (object graph construction).
  2. `ddraw_surface_add_iface()` / `ddraw_surface_release_iface()` / `ddraw_surface_cleanup()` (lifetime).
  3. `ddraw_surface_update_frontbuffer()` + `Flip/Blt/Lock/Unlock` hot paths.
  4. Attachment management (`Add/Delete/Get/EnumAttachedSurface`).
  5. Feature state (`SetPalette`, `SetColorKey`, clipper, private data, gamma).
- Keep track of “version adapter” wrappers: most v1-v4 methods forward to v7 core behavior with parameter conversion.

