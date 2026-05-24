# Research: sources/graphics/mesa/src/gallium/include/mesa_interface.h

Source group: `group-021214-88f506841a83`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/include/mesa_interface.h`

### Purpose
Defines Mesa/Gallium’s DRI interface ABI between loaders (GLX/EGL/GBM/X server paths) and drivers.  
It is a contract header: extension names, versioned structs, callback signatures, tokens, flags, error codes, and capability enums.

### Important symbols and configuration surface
- Base ABI type: `__DRIextension { name, version }` with strict versioned extension evolution.
- Core loader/driver entry points:
  - `__DRIcoreExtension` (`createNewScreen`, `createNewContext`, `bindContext`, `swapBuffersWithDamage`, etc.).
  - Common function typedefs: `__DRIcreateNewScreen2Func`, `__DRIcreateNewScreen3Func`, `__DRIcreateContextAttribsFunc`.
- Loader-facing extensions:
  - `__DRIswrastLoaderExtension` (software raster image put/get paths incl SHM variants).
  - `__DRIimageLoaderExtension` (buffer allocation, front flush, capabilities, swap flush).
  - `__DRImutableRenderBufferLoaderExtension` (shared-buffer display signaling).
  - `__DRIimageLookupExtension` (EGLImage validation/lookup split for lock safety).
- Mesa-internal bridge:
  - `__DRImesaCoreExtension` (`__DRI_MESA`) with `version_string`, `createContext`, `initScreen`, `createNewScreen3`.
  - Build compatibility marker: `MESA_INTERFACE_VERSION_STRING`.
- Large token/flag namespace:
  - Config attrs: `__DRI_ATTRIB_*` (+ bitmasks like render type, caveat, texture targets, swap method).
  - API/context attrs/errors: `__DRI_API_*`, `__DRI_CTX_ATTRIB_*`, `__DRI_CTX_ERROR_*`.
  - Image use/transfer/query/capabilities: `__DRI_IMAGE_USE_*`, `__DRI_IMAGE_ATTRIB_*`, `__DRI_IMAGE_ERROR_*`, `__DRI_IMAGE_CAP_*`.
  - Buffer attachments: `__DRI_BUFFER_*`, `__DRIbuffer`.
  - YUV/range/chroma/compression enums for image metadata.

### Dependencies
- Direct includes: `<stdbool.h>`, `<stdint.h>`.
- Forward-declared opaque types: `dri_screen`, `dri_context`, `dri_drawable`, `dri_config`, `dri_image`.
- Semantic dependency on external protocol/token ecosystems (GLX/EGL/DRM/Wayland) via aliasing comments and numeric compatibility requirements.

### Integration role
- Central compatibility seam across multiple frontends/backends (X server DRI2 paths, EGL image paths, swrast, GBM/GLX/EGL loaders).
- Encodes how loaders advertise capabilities/extensions to drivers at screen creation.
- Enables coexistence of old/new interfaces through extension versioning rather than ABI breakage.

### Risks and sharp edges
- ABI fragility: changing enum/token values or callback signatures can break loader/driver interoperability.
- Version-gating complexity: callers must both compile-time guard and runtime-check extension versions.
- Locking/lifetime hazards: callbacks pass opaque pointers and raw buffers/SHM/fd handles; misuse can cause deadlocks/leaks/UAF.
- Cross-project token alias constraints (GLX/EGL) require strict numeric stability.
- “Used by X server / not used” comments imply divergent behavior paths that are easy to regress.

### Study notes
- Read this file as a registry, not implementation logic.
- Map each extension struct to its consumer path (X server, EGL, swrast, Mesa-internal).
- Focus on version jumps (`\since`, comments about server-supported versions) to understand compatibility boundaries.
- Track constants that must alias external specs; these are high-risk for accidental breakage during refactors.

