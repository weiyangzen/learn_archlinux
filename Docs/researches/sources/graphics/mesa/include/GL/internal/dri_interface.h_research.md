# Research: sources/graphics/mesa/include/GL/internal/dri_interface.h

Source group: `group-020642-4619d52bda58`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/include/GL/internal/dri_interface.h`

### Purpose
Defines the public C ABI between Mesa DRI drivers and window-system loaders (GLX/EGL/X server paths).  
This header is the contract for screen/context/drawable lifecycle, buffer exchange, image sharing, synchronization, and feature discovery via versioned extensions.

### Important symbols and configuration
- `__DRIextension` base struct (`name`, `version`) is the core compatibility mechanism.
- Extension-name/version macros gate behavior, e.g. `__DRI_CORE`, `__DRI_DRI2`, `__DRI_IMAGE`, `__DRI_IMAGE_LOADER`, `__DRI2_FLUSH`, `__DRI2_FENCE`, `__DRI2_INTEROP`.
- Function-table structs define ABI entrypoints, e.g.:
  - `__DRIcoreExtensionRec`: core object creation/bind/swap.
  - `__DRIdri2ExtensionRec` and `__DRIdri2LoaderExtensionRec`: DRI2 screen/drawable/context + loader buffer callbacks.
  - `__DRIimageExtensionRec`: dma-buf/import/export/modifier/image mapping API (very large, versioned up to 22 here).
  - `__DRIimageLoaderExtensionRec` / `__DRIimageDriverExtensionRec`: EGL/DRI3-style image-backed presentation path.
- Key enums/tokens:
  - Context API and attribs (`__DRI_API_*`, `__DRI_CTX_ATTRIB_*`, `__DRI_CTX_ERROR_*`).
  - Config attribs (`__DRI_ATTRIB_*`) and swap method tokens.
  - Buffer attachments (`__DRI_BUFFER_*`) and image buffer masks (`__DRI_IMAGE_BUFFER_*`).
  - YUV colorspace/range/chroma enums and fixed-rate compression enums.
- Compatibility notes are embedded inline (`since version N`, deprecated fields, “not used by X server”).

### Dependencies
- Direct includes: `<stdbool.h>`, `<stdint.h>`.
- Uses standard integer/boolean C ABI types and opaque forward declarations (`__DRIscreen`, `__DRIcontext`, `__DRIdrawable`, etc.).
- Interacts conceptually with GLX/EGL/DRM dma-buf/fence ecosystems via shared tokens and fd-based APIs, but keeps them abstract in this header.

### Integration role
- Central handshake layer between:
  - Driver-provided extension tables (exported symbols like `__driDriverGetExtensions_*`).
  - Loader-provided callbacks passed into driver screen creation.
- Enables incremental evolution without hard ABI breaks by adding new extensions or bumping extension versions.
- Serves multiple backends/eras at once (legacy DRI1 remnants, DRI2, swrast, image/EGL/DRI3, Android mutable render buffer).

### Risks and sharp edges
- ABI fragility: struct layout/order and function signatures are fixed; accidental changes break binary compatibility.
- Version skew: callers must runtime-check extension version before calling newer function pointers.
- Deprecated paths remain for compatibility (`xml` field fallback, legacy constructors, old image APIs), increasing maintenance complexity.
- Many APIs are fd- and sync-heavy (`createImageFromFds*`, fence fds); ownership/lifetime mistakes can cause leaks, deadlocks, or stale synchronization.
- Undefined-behavior zones are explicitly documented for misuse (damage regions, overlapping planar writes, invalid call timing).

### Study notes
- Read this file as a taxonomy of extension families, not as implementation logic.
- Track evolution by following `\since` tags and `*_VERSION` macros.
- For practical tracing, map each extension table here to its implementation in Mesa drivers and to loader call sites in GLX/EGL codepaths.
- Prioritize understanding of modern hot paths: `DRI_DRI2`, `DRI_IMAGE`, `DRI_IMAGE_LOADER`, fence/sync, dma-buf modifiers.

