# Research: sources/gaming/wine/dlls/d3drm/viewport.c

Source group: `group-018644-1cb5e987942c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/d3drm/texture.c`

- **Purpose**
  - Implements `IDirect3DRMTexture`, `IDirect3DRMTexture2`, and `IDirect3DRMTexture3` on top of one `struct d3drm_texture`.
  - Handles texture initialization from BMP file, `D3DRMIMAGE`, or `IDirectDrawSurface`, plus object metadata/lifecycle.

- **Important symbols and behavior**
  - `impl_from_IDirect3DRMTexture*()` maps interface pointers to the shared implementation object.
  - `d3drm_texture_load()` parses BMP data via file mapping and builds a `D3DRMIMAGE`.
  - `d3drm_image_load_8()` and `d3drm_image_load_32()` build internal image buffers.
  - `d3drm_image_palettise()` attempts 24-bit-to-8-bit palette reduction first; falls back to 32-bit RGBA if >256 colors.
  - `d3drm_validate_image()` enforces minimal image validity (`buffer1`, RGB masks or palette).
  - Destroy path: `d3drm_texture_destroy()` cleans object callbacks, releases held `IDirect3DRM` and `IDirectDrawSurface`, then frees.
  - Interface v1/v2 mostly forward to v3 implementation; v3 owns real state and logic.
  - Default created state (`d3drm_texture_create`): `max_colors=8`, `max_shades=16`, decal size `1.0f x 1.0f`, transparency `FALSE`.

- **Dependencies**
  - Internal helpers: `d3drm_object_*` lifecycle/name/callback utilities from `d3drm_private.h`.
  - COM dependencies: `IDirect3DRM`, `IDirectDrawSurface`, legacy D3DRM texture interfaces.
  - Win32 APIs for loading: `CreateFileA`, `CreateFileMappingW`, `MapViewOfFile`, `UnmapViewOfFile`, etc.

- **Integration role**
  - Compatibility layer for old D3DRM texture API generations, centralizing logic in v3.
  - Bridges app-facing image/surface initialization into Wine’s D3DRM object model and reference/callback system.

- **Risks / gaps**
  - Many methods are stubbed (`E_NOTIMPL`): clone, resource init variants, change notifications, mipmap/caching/downsample/validation callbacks, some decal APIs.
  - `InitFromImage`/`InitFromSurface` intentionally leak one `IDirect3DRM` ref when already initialized (explicit comment), preserving native behavior but surprising for leak analysis.
  - `GetSurface()` does not guard against `texture->surface == NULL` before `AddRef`, so misuse on non-surface textures could crash if invariants are broken.
  - BMP loader accepts only BITMAPINFOHEADER v1 and only 8bpp/24bpp(->32)/32bpp paths.
  - Potential handle misuse risk in size query path (`GetFileSizeEx` called on mapping handle), worth validating against expected Win32 semantics.

- **Study notes**
  - This file is a good example of Wine’s “single backing object + multiple COM vtbl façades” pattern.
  - The palette conversion path is correctness-first, not performance-oriented (O(pixel_count * palette_size) search).

---

## `sources/gaming/wine/dlls/d3drm/viewport.c`

- **Purpose**
  - Implements `IDirect3DRMViewport` and `IDirect3DRMViewport2`.
  - Wraps an underlying `IDirect3DViewport` and tracks camera/device/clip/projection state.

- **Important symbols and behavior**
  - `d3drm_viewport2_Init()` is core setup:
  - Validates device/camera/dimensions.
  - Creates D3D viewport and material, attaches viewport to D3D device.
  - Initializes viewport transform parameters (`D3DVIEWPORT`) and default clip planes.
  - Converts frame3 camera to frame1 interface for storage.
  - `d3drm_update_background_material()` syncs background material diffuse color with scene background (`GetSceneBackground`).
  - `Clear()` maps D3DRM clear flags to D3D clear flags and conditionally clears z-buffer if attached.
  - Setters/getters for front/back/field/plane/projection/camera mostly update cached state with basic validation.
  - Destroy path releases D3D viewport/material/camera and one `IDirect3DRM` ref if initialized.

- **Dependencies**
  - Internal: `d3drm_object_*`, `unsafe_impl_from_*` helpers, `struct d3drm_device`/`struct d3drm_frame`.
  - COM: `IDirect3DRM*`, `IDirect3D*`, `IDirectDrawSurface`.
  - Uses old Direct3D immediate-mode constructs (`IDirect3DViewport`, `D3DMATERIALHANDLE`, `D3DVIEWPORT`).

- **Integration role**
  - Acts as the D3DRM-side viewport abstraction that coordinates camera/device state and delegates low-level clear/background work to Direct3D.
  - Provides version bridging (v1 methods forwarding to v2 where possible).

- **Risks / gaps**
  - Large API surface remains stubbed (`Render`, transform/inverse transform, configure, force update, pick, uniform scaling, vector transforms, many positional getters).
  - Several getters return `E_NOTIMPL` cast to scalar return types (`LONG`/`DWORD`), which is semantically odd for callers expecting dimensions/positions.
  - `GetCamera` v1 path obtains a `Frame3` via QI and converts to impl pointer without obvious release of the intermediate interface; review refcount ownership.
  - Clip/projection setters update cached fields but do not obviously propagate full projection math to D3D viewport (outside init/clear paths).

- **Study notes**
  - File reflects partial-but-usable implementation strategy: object identity/lifecycle is complete, but many rendering/math operations are placeholders.
  - Useful reference for Wine’s error-code style (`D3DRMERR_BADOBJECT`, `D3DRMERR_BADVALUE`) and refcount cleanup-on-failure patterns in init routines.

