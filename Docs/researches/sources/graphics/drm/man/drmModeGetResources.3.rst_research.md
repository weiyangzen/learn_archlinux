# Research: sources/graphics/drm/man/drmModeGetResources.3.rst

Source group: `group-020527-f7f0ddc5ee5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/drm/man/drm-kms.7.rst`
- **Purpose:** High-level KMS (Kernel Mode-Setting) conceptual guide and workflow for libdrm users managing display pipelines.
- **Important symbols/config:** Core objects are `CRTC`, `Plane`, `Encoder`, `Connector`, `Framebuffer`; key calls include `drmSetMaster`, `drmModeGetResources`, `drmModeGetConnector`, `drmModeAddFB/AddFB2`, `drmModeSetCrtc`, `drmModePageFlip`, `drmModeSetPlane`, cursor APIs.
- **Dependencies:** Requires `xf86drm.h` and `xf86drmMode.h`; relies on `drm-memory(7)` for backing buffer allocation.
- **Integration role:** Serves as the bridge from abstract DRM concepts to practical display setup order (resource discovery → connector/CRTC selection → mode selection → FB creation → CRTC programming → flips/overlays).
- **Risks/footguns:** Mastership requirement (`drmSetMaster`) is strict; limited plane/cursor hardware; clone support is hardware-dependent; immediate `drmModeSetCrtc` can tear if not synchronized with vblank/page-flip.
- **Study notes:** The included CRTC-selection example is the key algorithmic part: iterate connector encoders, test `possible_crtcs`, avoid already-used CRTCs.

### `sources/graphics/drm/man/drm-memory.7.rst`
- **Purpose:** Explains DRM memory-management layers, especially generic paths (`Dumb Buffers`, `GEM`, `TTM`) and when driver-specific APIs are unavoidable.
- **Important symbols/config:** Ioctls `DRM_IOCTL_MODE_CREATE_DUMB`, `...MAP_DUMB`, `...DESTROY_DUMB`, `DRM_IOCTL_GEM_FLINK`, `DRM_IOCTL_GEM_OPEN`; structs `drm_mode_create_dumb`, `drm_mode_map_dumb`, `drm_mode_destroy_dumb`, `drm_gem_flink`, `drm_gem_open`.
- **Dependencies:** Uses `xf86drm.h`; dumb buffers integrate with KMS via `drmModeAddFB`; references auth path `drmAuthMagic`; cross-process sharing can use `drm-prime(7)`/DMA-BUF.
- **Integration role:** Defines how scanout/render buffers are created, mapped, shared, and destroyed underneath KMS and higher graphics stacks (Mesa/libgbm/OpenGL).
- **Risks/footguns:** Dumb buffers are often CPU-only and poor for accelerated rendering; GEM creation is not fully generic (driver ioctl differences); FLINK names are guessable (weak access control) vs PRIME fd sharing.
- **Study notes:** Treat this page as capability boundaries: generic for simple scanout/mapping, driver-specific for serious GPU execution paths.

### `sources/graphics/drm/man/drm.7.rst`
- **Purpose:** Top-level DRM framework overview: device model, authentication/mastering, mode-setting, and memory-management architecture.
- **Important symbols/config:** Device node example `/dev/dri/card0`; key control calls `drmSetMaster`, `drmAuthMagic`; emphasizes ioctl-based ABI wrapped by `libdrm`.
- **Dependencies:** Conceptually depends on `drm-kms(7)` and `drm-memory(7)` for detailed operational APIs.
- **Integration role:** Entry-point documentation that frames where specialized man pages fit in the stack.
- **Risks/footguns:** Interface availability is driver-dependent (`EINVAL` for unsupported operations); only one DRM master can modify core display state.
- **Study notes:** Use this file first for mental model, then descend into KMS and memory pages for implementation details.

### `sources/graphics/drm/man/drmAvailable.3.rst`
- **Purpose:** Documents `drmAvailable()` as a minimal runtime check for presence of a loaded DRM kernel driver.
- **Important symbols/config:** `int drmAvailable(void);` returns `1` if loaded, else `0`.
- **Dependencies:** `xf86drm.h`; related to `drmOpen(3)` for actual device access.
- **Integration role:** Fast preflight probe before attempting fuller DRM initialization.
- **Risks/footguns:** Binary availability signal only; does not validate specific feature support (KMS, GEM, driver capabilities).
- **Study notes:** Use as coarse gate, not as a capability matrix.

### `sources/graphics/drm/man/drmHandleEvent.3.rst`
- **Purpose:** Defines event consumption API for pending DRM fd events after poll/select readiness.
- **Important symbols/config:** `drmHandleEvent(int fd, drmEventContextPtr evctx)`; `drmEventContext` with `version`, `vblank_handler`, `page_flip_handler`.
- **Dependencies:** `xf86drm.h`; operationally tied to page-flip and vblank producers (`drmModePageFlip`, `drmWaitVBlank`).
- **Integration role:** Core async dispatch point for frame-timing loops and non-blocking display update flows.
- **Risks/footguns:** Must be called only when fd readable; malformed/short reads return `-1`; callback ABI is versioned, so context initialization correctness matters.
- **Study notes:** In render loops, this is the callback pump that closes the page-flip scheduling cycle.

### `sources/graphics/drm/man/drmModeGetResources.3.rst`
- **Purpose:** Documents retrieval of current display resource topology/state via `drmModeGetResources`.
- **Important symbols/config:** `drmModeRes` fields: `count_*` + id arrays (`fbs`, `crtcs`, `connectors`, `encoders`), framebuffer dimension limits (`min_*`, `max_*`).
- **Dependencies:** `xf86drm.h`, `xf86drmMode.h`; follow-up APIs for each id type (`drmModeGetConnector`, `drmModeGetEncoder`, etc.); must free via `drmModeFreeResources`.
- **Integration role:** First discovery call in most KMS setups; provides IDs needed for subsequent detailed queries and mode programming.
- **Risks/footguns:** Returned IDs are only handles into further calls; forgetting `drmModeFreeResources` leaks; connector presence does not imply active/connected sink.
- **Study notes:** Treat as inventory snapshot feeding CRTC/encoder/connector matching logic.

### `sources/graphics/drm/man/meson.build`
- **Purpose:** Build-system manifest for converting selected `.rst` man sources into installed manpages.
- **Important symbols/config:** `rst_pages` list (name, section), looped `custom_target`; conversion command uses `prog_rst2man`; install path is `mandir/man<section>`.
- **Dependencies:** Meson, `prog_rst2man` tool availability, corresponding `.rst` filenames matching `name.section.rst`.
- **Integration role:** Canonical linkage between documentation sources and packaged manual outputs.
- **Risks/footguns:** Any new manpage must be added to `rst_pages` or it will not build/install; name/section mismatch breaks target generation.
- **Study notes:** This file defines documentation coverage in build artifacts; useful checkpoint when auditing missing manpages.

