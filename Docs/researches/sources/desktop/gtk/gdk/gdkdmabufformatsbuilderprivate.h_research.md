# Research: sources/desktop/gtk/gdk/gdkdmabufformatsbuilderprivate.h

Source group: `group-010453-62823de72ec2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gdk/gdkdeviceprivate.h`
- **Purpose:** Internal `GdkDevice` contract: concrete struct layout, class vfuncs, grab status, and event mask flags used across backend/device code.
- **Key symbols/config:** `GdkGrabStatus`, internal `GdkEventMask` bitfield, `_GdkDevice` fields (`associated`, `physical_devices`, `axes`, `seat`, `last_tool`, `timestamp`), class vfuncs (`grab`, `ungrab`, `surface_at_position`, `set_surface_cursor`), and helpers for axis translation/grab info.
- **Dependencies/integration:** Ties `GdkDevice` to `GdkSeat`, `GdkSurface`, `GdkDisplay`, `GdkDeviceTool`; used by display/grab/event routing code.
- **Risks/study notes:** Private struct ABI is fragile; dual logical/physical linkage must stay consistent; axis translation helpers are critical for tablet correctness and easy to regress.

### `sources/desktop/gtk/gdk/gdkdevicetool.c`
- **Purpose:** Implements `GdkDeviceTool` as a lightweight `GObject` representing physical tablet tools.
- **Key symbols/config:** Construct-only props: `serial`, `tool-type`, `axes`, `hardware-id`; constructor `gdk_device_tool_new()`; getters for serial/hw id/type/axes.
- **Dependencies/integration:** Uses `gdkdevicetoolprivate.h` storage and enum types from `gdkenumtypes.h`; referenced from device tracking (`GdkDevice.last_tool`).
- **Risks/study notes:** No mutability after construction (good for identity), but correctness depends on backend supplying stable serial/hardware IDs.

### `sources/desktop/gtk/gdk/gdkdevicetool.h`
- **Purpose:** Public API for querying device tool identity/capabilities.
- **Key symbols/config:** `GdkDeviceToolType` enum (pen/eraser/brush/etc), type macros, getters (`get_serial`, `get_hardware_id`, `get_tool_type`, `get_axes`).
- **Dependencies/integration:** Public-facing counterpart to private implementation; consumed by apps/tool-aware input handlers.
- **Risks/study notes:** Enum is coarse-grained; callers should prefer hardware ID + serial for robust differentiation.

### `sources/desktop/gtk/gdk/gdkdevicetoolprivate.h`
- **Purpose:** Internal object layout and constructor declaration for `GdkDeviceTool`.
- **Key symbols/config:** `_GdkDeviceTool` struct fields (`serial`, `hw_id`, `type`, `tool_axes`), `gdk_device_tool_new()`.
- **Dependencies/integration:** Included by implementation and internal users that need direct field access.
- **Risks/study notes:** Private field ordering/layout changes affect all internal code using direct access.

### `sources/desktop/gtk/gdk/gdkdihedral.c`
- **Purpose:** Implements D4 (square symmetry) transform math utilities.
- **Key symbols/config:** `gdk_dihedral_get_mat2`, `gdk_dihedral_combine`, `gdk_dihedral_invert`, `gdk_dihedral_swaps_xy`, `gdk_dihedral_get_name`; compact bit-encoded group operations.
- **Dependencies/integration:** Paired with `gdkdihedralprivate.h`; likely used in monitor/output transform and coordinate handling.
- **Risks/study notes:** Bitwise formulas are fast but opaque; matrix component mapping (`xx/xy/yx/yy`) deserves careful verification when debugging transform bugs.

### `sources/desktop/gtk/gdk/gdkdihedralprivate.h`
- **Purpose:** Private definition of `GdkDihedral` enum and transform APIs.
- **Key symbols/config:** 8 transforms (`NORMAL`..`FLIPPED_270`) with CSS equivalence docs and explicit note about inverse mapping to Wayland `wl_output_transform`.
- **Dependencies/integration:** GLib-only dependency; central contract for orientation/flip composition.
- **Risks/study notes:** Inverse-encoding detail is easy to misuse when bridging with compositor/backend APIs.

### `sources/desktop/gtk/gdk/gdkdisplay.c`
- **Purpose:** Core `GdkDisplay` implementation: lifecycle, event queueing, grabs, seats/monitors, clipboard, GL/EGL/Vulkan setup, dma-buf capability aggregation.
- **Key symbols/config:** Properties (`composited`, `rgba`, `shadow-width`, `input-shapes`, `dmabuf-formats`), signals (`opened`, `closed`, `seat-added`, `seat-removed`, `setting-changed`), private GL/EGL state, grab tables and pointer tracking.
- **Dependencies/integration:** Integrates with display manager, devices/seats, event system, clipboard, monitor model, GL/EGL (`epoxy`), Vulkan, dma-buf modules.
- **Risks/study notes:** Complex grab state transitions and serial windows are regression-prone; backend feature probing/error caching paths are subtle; async dma-buf format init relies on main context timing and atomic publication.

### `sources/desktop/gtk/gdk/gdkdisplay.h`
- **Purpose:** Public `GdkDisplay` API surface.
- **Key symbols/config:** Open/close/default display APIs, device-grab query, clipboard, monitor and keymap translation helpers, GL prep/context creation, dma-buf formats getter, deprecations around startup notification and `put_event`.
- **Dependencies/integration:** Front door for most display/system interactions in GTK apps.
- **Risks/study notes:** Some APIs are backend-dependent in behavior; deprecated calls still present for compatibility.

### `sources/desktop/gtk/gdk/gdkdisplaymanager.c`
- **Purpose:** Singleton manager for backend selection, display opening, default-display tracking, and opened-display notifications.
- **Key symbols/config:** `gdk_set_allowed_backends`, backend table (`android/macos/win32/wayland/x11/broadway` by build flags), env override `GDK_BACKEND`, signal `display-opened`, property `default-display`.
- **Dependencies/integration:** Works with backend-specific openers and `GdkDisplay` lifecycle hooks (`_add_display`, `_remove_display`).
- **Risks/study notes:** Backend ordering/filter logic is string-driven and easy to misconfigure; static `allowed_backends` lifetime is process-global.

### `sources/desktop/gtk/gdk/gdkdisplaymanager.h`
- **Purpose:** Public API for `GdkDisplayManager`.
- **Key symbols/config:** Access singleton, get/set default display, list displays, open display, set allowed backends.
- **Dependencies/integration:** Thin declaration layer over manager implementation.
- **Risks/study notes:** `set_allowed_backends()` must be called before display opening/GTK init to take effect.

### `sources/desktop/gtk/gdk/gdkdisplaymanagerprivate.h`
- **Purpose:** Internal struct/class layout for display manager.
- **Key symbols/config:** `_GdkDisplayManager` fields (`default_display`, `displays`), class signal hook `display_opened`, internal add/remove helpers.
- **Dependencies/integration:** Used by manager internals and display code on open/close.
- **Risks/study notes:** Default-display switching behavior depends on correct add/remove ordering.

### `sources/desktop/gtk/gdk/gdkdisplayprivate.h`
- **Purpose:** Internal `GdkDisplay` data model and vfunc contract for backends.
- **Key symbols/config:** Full `_GdkDisplay` state (event queue, grabs, seats, GL/EGL/Vulkan/dmabuf state), `GdkDisplayClass` backend hooks, grab/pointer helper structs and private function declarations.
- **Dependencies/integration:** Central internal header consumed by most backend and rendering subsystems.
- **Risks/study notes:** High coupling; changes here ripple widely. Vfunc requirements (`toplevel_type`, `popup_type`, rendering types) are backend correctness critical.

### `sources/desktop/gtk/gdk/gdkdmabuf.c`
- **Purpose:** Linux dma-buf utilities: format advertisement for mmap path, fd sync/ioctl helpers, mmap download path, buffer sanitization, disjoint-plane checks, and byte->dmabuf creation.
- **Key symbols/config:** `gdk_dmabuf_get_mmap_formats`, `gdk_dmabuf_download_mmap`, `gdk_dmabuf_sanitize`, `gdk_dmabuf_import_sync_file`/`export_sync_file`, `gdk_dmabuf_new_for_bytes` (`memfd` + `/dev/udmabuf`).
- **Dependencies/integration:** Depends on Linux DMA_BUF ioctls, optional `UDMABUF`, memory format conversion APIs; fallback/aux path for `GdkDmabufTexture` download.
- **Risks/study notes:** Sanitization intentionally incomplete (size checks omitted there); many kernel/driver capability assumptions; error paths warn but may continue with potential visual glitches.

### `sources/desktop/gtk/gdk/gdkdmabufdownloader.c`
- **Purpose:** Interface glue for pluggable dma-buf downloaders.
- **Key symbols/config:** `GdkDmabufDownloader` interface, wrappers `close()` and `download()`.
- **Dependencies/integration:** Implemented by EGL/Vulkan-backed downloader objects; used by `GdkDmabufTexture` download pipeline.
- **Risks/study notes:** Wrapper assumes implementation provides vfuncs; missing vfuncs would fail at runtime.

### `sources/desktop/gtk/gdk/gdkdmabufdownloaderprivate.h`
- **Purpose:** Private interface declaration for dma-buf download providers.
- **Key symbols/config:** Interface methods `close` and `download(texture, data, layout, color_state)`.
- **Dependencies/integration:** Bridges renderer/downloader implementations into display/texture internals.
- **Risks/study notes:** API contract is synchronous from caller perspective; implementation latency affects texture download stalls.

### `sources/desktop/gtk/gdk/gdkdmabufegl.c`
- **Purpose:** EGL/GL dma-buf integration: discover supported formats/modifiers, create `EGLImage` from dma-buf, import into GL textures (single/multiplane), and initialize EGL-based downloader.
- **Key symbols/config:** `gdk_dmabuf_egl_import_dmabuf`, `..._multiplane`, `gdk_dmabuf_egl_init`, format collectors/builders for internal/external/advertised sets, implicit-modifier handling.
- **Dependencies/integration:** Requires `HAVE_DMABUF && HAVE_EGL`, GL context current, `epoxy` EGL extension funcs, GSK GL renderer as downloader implementation.
- **Risks/study notes:** Extension/driver variability is high; external-only formats + GLES path is delicate; opportunistic implicit modifier support can mask driver quirks.

### `sources/desktop/gtk/gdk/gdkdmabufeglprivate.h`
- **Purpose:** Private declarations for EGL dma-buf import/init functions.
- **Key symbols/config:** Conditional prototypes for import helpers; unconditional `gdk_dmabuf_egl_init(display)`.
- **Dependencies/integration:** Included by internal GL/dmabuf consumers.
- **Risks/study notes:** Compile-time feature guards split behavior significantly across platforms/builds.

### `sources/desktop/gtk/gdk/gdkdmabufformats.c`
- **Purpose:** Implements boxed `GdkDmabufFormats` container with refcounting and query operations.
- **Key symbols/config:** `ref/unref`, `get_n_formats`, `get_format`, `contains`, `equal`, private constructor/peek.
- **Dependencies/integration:** Used by display capability reporting and builder aggregation.
- **Risks/study notes:** Refcount is plain int (not atomic); thread safety depends on higher-level ownership patterns.

### `sources/desktop/gtk/gdk/gdkdmabufformats.h`
- **Purpose:** Public API for querying supported dma-buf format/modifier pairs.
- **Key symbols/config:** Type registration, ref mgmt, iteration/query helpers, equality API.
- **Dependencies/integration:** Returned by `gdk_display_get_dmabuf_formats()`.
- **Risks/study notes:** Linux-centric feature; callers on non-dma-buf setups should expect empty sets.

### `sources/desktop/gtk/gdk/gdkdmabufformatsbuilder.c`
- **Purpose:** Mutable builder for accumulating dma-buf formats before freezing into sorted deduplicated `GdkDmabufFormats`.
- **Key symbols/config:** Dynamic array helpers via `gdkarrayimpl.c`, add single/multiple formats, `free_to_formats()` does sort+dedupe.
- **Dependencies/integration:** Used by mmap/EGL/Vulkan format discovery pipelines.
- **Risks/study notes:** Duplicate retention until finalize is intentional; compare function arithmetic is compact and worth scrutiny on edge values.

### `sources/desktop/gtk/gdk/gdkdmabufformatsbuilderprivate.h`
- **Purpose:** Private builder API declarations.
- **Key symbols/config:** Constructor, finalize-to-formats, add format(s).
- **Dependencies/integration:** Internal-only helper header for capability aggregation code.
- **Risks/study notes:** No explicit ownership annotations in declarations; callers must follow builder lifecycle discipline.

### `sources/desktop/gtk/gdk/gdkdmabufformatsprivate.h`
- **Purpose:** Private format-pair struct and low-level constructor/peek APIs.
- **Key symbols/config:** `GdkDmabufFormat { fourcc, modifier }`, `gdk_dmabuf_formats_new`, `..._peek_formats`.
- **Dependencies/integration:** Shared between builder and boxed container implementation.
- **Risks/study notes:** Exposes raw array view; misuse can bypass encapsulation expectations.

### `sources/desktop/gtk/gdk/gdkdmabuffourccprivate.h`
- **Purpose:** Compatibility shim for DRM fourcc/modifier constants across varying kernel/libdrm headers.
- **Key symbols/config:** Fallback definitions for `DRM_FORMAT_MOD_INVALID`, `DRM_FORMAT_MOD_LINEAR`, `fourcc_code`, and a large set of `DRM_FORMAT_*` values.
- **Dependencies/integration:** Included by dma-buf modules to normalize build environments.
- **Risks/study notes:** Massive macro surface increases chance of collisions/divergence from upstream definitions.

### `sources/desktop/gtk/gdk/gdkdmabufprivate.h`
- **Purpose:** Core private dma-buf struct/API declaration shared by texture and backend code.
- **Key symbols/config:** `GdkDmabuf` with up to 4 planes (`fd`, `stride`, `offset`), close/layout helpers, plus Linux-only ops under `HAVE_DMABUF`.
- **Dependencies/integration:** Central glue between builders, textures, EGL/Vulkan importers, and mmap fallback.
- **Risks/study notes:** Plane semantics and modifier correctness are foundational; invalid combinations fail late in downstream paths.

### `sources/desktop/gtk/gdk/gdkdmabuftexture.c`
- **Purpose:** `GdkTexture` subclass backed by dma-buf; validates/creates texture from builder and implements download fallback chain.
- **Key symbols/config:** `gdk_dmabuf_texture_new_from_builder`, object fields (`display`, `dmabuf`, destroy callback), download path tries EGL downloader, Vulkan downloader, then mmap.
- **Dependencies/integration:** Depends on display dma-buf capabilities, memory format mapping, downloader interface, builder internals.
- **Risks/study notes:** Download implementation uses `g_main_context_invoke` plus spin-wait, which can be CPU-heavy and potentially deadlock-prone if callback scheduling/context assumptions break.

### `sources/desktop/gtk/gdk/gdkdmabuftexture.h`
- **Purpose:** Public type/error declarations for dma-buf texture objects.
- **Key symbols/config:** `GDK_TYPE_DMABUF_TEXTURE`, cast/check macros, `GDK_DMABUF_ERROR` quark, autoptr cleanup.
- **Dependencies/integration:** Public-facing companion to private constructor/builder path.
- **Risks/study notes:** Creation is intentionally indirect (via builder), so this header is mostly identification/error surface.

### `sources/desktop/gtk/gdk/gdkdmabuftexturebuilder.c`
- **Purpose:** Public builder object for constructing `GdkTexture` from dma-buf metadata/planes, with optional update-diff hints.
- **Key symbols/config:** Properties for display, dimensions, fourcc/modifier, planes, premultiplied, color-state, update texture/region; `build()` validates mandatory fields and feature availability.
- **Dependencies/integration:** Feeds `gdk_dmabuf_texture_new_from_builder`; integrates with display capability queries and color-state APIs.
- **Risks/study notes:** Caller must manage fd lifetime correctly until texture release; invalid plane geometry/format/modifier combos surface as runtime build errors.

