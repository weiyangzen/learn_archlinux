# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/egl/gstglcontext_egl_private.h

Source group: `group-024755-e2a9b992cd98`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/egl/egl.h`
- **Purpose:** Umbrella include for the EGL-specific GL layer in GStreamer.
- **Important symbols/config:** No symbols; only aggregates `gstegl.h`, `gsteglimage.h`, `gstgldisplay_egl.h`, `gstglmemoryegl.h`, and EGL-device display support.
- **Dependencies:** Core GL headers plus all EGL subcomponents in this folder.
- **Integration role:** Single public entry point so users can include one header for EGL functionality.
- **Risks:** Mostly include-order/ABI exposure risk if any downstream header changes.
- **Study notes:** Treat this as module boundary glue, not logic.

## `.../egl/gstegl.c`
- **Purpose:** Small EGL utility implementation.
- **Important symbols/config:** `gst_egl_get_error_string(EGLint err)` maps EGL error codes to short strings.
- **Dependencies:** `gstegl.h`, EGL constants.
- **Integration role:** Shared error reporting path used across EGL display/context/image code.
- **Risks:** Unknown/new EGL error codes collapse to `"unknown"`; diagnostics can lose precision.
- **Study notes:** Central place to extend when new EGL errors are handled.

## `.../egl/gstegl.h`
- **Purpose:** Public EGL helper API and EGL include compatibility layer.
- **Important symbols/config:**  
  - `gst_egl_get_error_string()` declaration.  
  - Compatibility typedefs for `EGLAttrib` and `EGLuint64KHR` when missing.  
  - Build guards for Dispmamx/GCC quirks and GI scanner behavior.
- **Dependencies:** `gstglconfig.h`, `gl-prelude.h`, system `EGL/egl.h` and `EGL/eglext.h`.
- **Integration role:** Normalizes EGL API surface across different EGL headers/toolchains.
- **Risks:** Preprocessor complexity can hide platform-specific compile issues.
- **Study notes:** Key file for portability assumptions.

## `.../egl/gsteglimage.c`
- **Purpose:** Core `GstEGLImage` implementation: wrap/create/destroy EGLImage and DMABUF import/export logic.
- **Important symbols/config:**  
  - Object lifecycle: `gst_egl_image_new_wrapped`, `gst_egl_image_get_image`, custom free/copy.  
  - Creation helpers: `_gst_egl_image_create()` chooses EGL 1.5 `eglCreateImage` vs `EGL_KHR_image_base`.  
  - DMABUF paths: `gst_egl_image_from_dmabuf*`, direct import checks, colorimetry/range attributes, modifier handling.  
  - Export path: `gst_egl_image_export_dmabuf()` via MESA extensions.  
  - Emulation check: `gst_egl_image_can_emulate()`.
- **Dependencies:** GL context/display EGL internals, video format metadata, DMABUF/DRM fourcc/modifier support, EGL extensions.
- **Integration role:** Main bridge between GStreamer video memory formats and EGLImage-backed GL textures.
- **Risks:**  
  - Extension/version-sensitive behavior; failures are runtime-driver dependent.  
  - DMABUF direct import limited to max 3 planes and modifier constraints.  
  - Format mapping must stay aligned with evolving DRM/GStreamer formats.
- **Study notes:** Most important file for zero-copy video interop behavior.

## `.../egl/gsteglimage.h`
- **Purpose:** Public API/type definition for `GstEGLImage`.
- **Important symbols/config:** `GstEGLImage` miniobject type, ref/unref inlines, destroy-notify callback type, DMABUF and texture constructors.
- **Dependencies:** GL forward types, GL format, video types (conditionally with DMABUF).
- **Integration role:** Public contract consumed by allocators, upload paths, and plugins.
- **Risks:** API has multiple constructors with different semantic guarantees (plane-wise vs direct multi-plane).
- **Study notes:** Read alongside `gsteglimage.c` for behavior details not obvious from signatures.

## `.../egl/gsteglimage_private.h`
- **Purpose:** Internal-only declarations for direct-DMABUF capability checks.
- **Important symbols/config:**  
  - `gst_egl_image_check_dmabuf_direct()`  
  - `gst_egl_image_check_dmabuf_direct_with_dma_drm()`
- **Dependencies:** GL context and video DMA DRM descriptors.
- **Integration role:** Lets nearby internals probe import compatibility without exposing API publicly.
- **Risks:** Internal/private coupling to EGL context implementation details.
- **Study notes:** Capability checks are separated for reuse and cleaner public header.

## `.../egl/gsteglimagecache.c`
- **Purpose:** Cache of `GstEGLImage` objects keyed by `GstMemory` (and plane index).
- **Important symbols/config:** `GstEGLImageCache`, `GstEGLImageCacheEntry`, `lookup/store/new/ref/unref`, weak-ref cleanup when memory dies.
- **Dependencies:** GLib atomics/mutex/hash table, miniobject weak refs, `GstEGLImage`.
- **Integration role:** Avoids repeated costly EGL image imports for reused memory.
- **Risks:**  
  - Caller must use `cache_entry`/`previous_mem` protocol correctly.  
  - Potential stale assumptions if memory identity reused unexpectedly.
- **Study notes:** Performance-oriented utility introduced in newer versions (1.26).

## `.../egl/gsteglimagecache.h`
- **Purpose:** Public API for EGL image cache.
- **Important symbols/config:** Opaque `GstEGLImageCache` and entry type plus lifecycle/lookup/store APIs.
- **Dependencies:** GStreamer memory/image types via included build context.
- **Integration role:** Exposes cache facility to import-heavy paths.
- **Risks:** API is low-level and stateful (caller-managed previous lookup state).
- **Study notes:** Use with care in multi-plane loops to benefit from fast path.

## `.../egl/gstglcontext_egl.c`
- **Purpose:** Full EGL backend for `GstGLContext`: context creation, config selection, activation, proc lookup, config export, and DMABUF modifier querying.
- **Important symbols/config:**  
  - Class vfunc wiring in `gst_gl_context_egl_class_init`.  
  - Config logic: `egl_config_to_structure`, `gst_gl_context_egl_choose_config`.  
  - Context creation flow: `gst_gl_context_egl_create_context`, API fallback OpenGL/GLES selection, window/pbuffer/surfaceless surface setup.  
  - Proc loading: module + `eglGetProcAddress` path.  
  - DMABUF capability cache: `gst_gl_context_egl_fetch_dma_formats`, `gst_gl_context_egl_get_format_modifiers`, `..._supports_modifier`, `..._append_all_drm_formats`.
- **Dependencies:** EGL APIs/extensions, platform window backends (X11/Wayland/Win32/GBM/etc.), GModule, GStreamer GL base classes.
- **Integration role:** Core runtime that makes EGL contexts usable for all higher EGL image/memory/display operations.
- **Risks:**  
  - Highly platform/driver dependent behavior and extension availability.  
  - Complex fallback paths can diverge across environments.  
  - Concurrency around one-time DMA format cache initialization is handled, but still subtle.
- **Study notes:** This is the architectural center of EGL support in this module.

## `.../egl/gstglcontext_egl_private.h`
- **Purpose:** Internal type/state definition for `GstGLContextEGL` and internal helpers.
- **Important symbols/config:** `GstGLContextEGL` struct fields (EGL handles, version, extensions, requested config, DMA format cache), `GstGLDmaModifier`, internal helper declarations.
- **Dependencies:** `gstglcontext.h`, `gstgldisplay_egl.h`.
- **Integration role:** Shared private contract between context implementation and closely related EGL helpers.
- **Risks:** Private struct evolution can break tightly-coupled internal users.
- **Study notes:** Good map of what EGL context state is persisted.

## `.../egl/gstgldisplay_egl.c`
- **Purpose:** `GstGLDisplayEGL` implementation: create/wrap EGLDisplay and map native display types to EGL platforms.
- **Important symbols/config:**  
  - `gst_gl_display_egl_get_from_native()` platform probing and fallback to `eglGetDisplay`.  
  - Constructors: default, surfaceless, wrap existing EGLDisplay.  
  - `gst_gl_display_egl_from_gl_display()` conversion/caching on generic display object.  
  - `gst_gl_display_egl_set_foreign()` lifetime ownership toggle.
- **Dependencies:** EGL extension probing, GL display base class, platform macros.
- **Integration role:** Supplies EGLDisplay objects consumed by EGL context/image/memory layers.
- **Risks:** Ownership (`foreign_display`) must match real external lifecycle to avoid double terminate/use-after-terminate.
- **Study notes:** Critical for embedding GStreamer into apps already managing EGL.

## `.../egl/gstgldisplay_egl.h`
- **Purpose:** Public API/type for `GstGLDisplayEGL`.
- **Important symbols/config:** Type macros, constructors, conversion helper, foreign ownership setter, cache key macro `GST_GL_DISPLAY_EGL_NAME`.
- **Dependencies:** `gstgldisplay.h`.
- **Integration role:** External entry point to get EGL display integration started.
- **Risks:** Misuse of foreign flag can cause lifecycle bugs.
- **Study notes:** Pairs with `.c` for ownership semantics.

## `.../egl/gstgldisplay_egl_device.c`
- **Purpose:** `GstGLDisplayEGLDevice` for EGLDeviceEXT-based display selection.
- **Important symbols/config:**  
  - `gst_gl_display_egl_device_new(device_index)` using `eglQueryDevicesEXT`.  
  - `gst_gl_display_egl_device_new_with_egl_device()`.
- **Dependencies:** EGL extension entry points and GL display base class.
- **Integration role:** Enables headless/device-oriented EGL setups independent of window-system displays.
- **Risks:** Hard dependency on `eglQueryDevicesEXT`; no support path if extension missing.
- **Study notes:** Useful for multi-GPU/explicit-device selection scenarios.

## `.../egl/gstgldisplay_egl_device.h`
- **Purpose:** Public API/type for EGLDevice-backed display object.
- **Important symbols/config:** Type macros, struct with `device` handle, two constructors.
- **Dependencies:** `gstgldisplay.h`.
- **Integration role:** Exposes device-based display selection to users/plugins.
- **Risks:** Assumes passed/wrapped device originated from EGL enumeration.
- **Study notes:** Since 1.18; complements standard EGL display path.

## `.../egl/gstglmemoryegl.c`
- **Purpose:** `GstGLMemoryEGL` allocator implementation for texture memory associated with EGLImage.
- **Important symbols/config:**  
  - Allocator type `GstGLMemoryEGLAllocator`.  
  - Accessors: `gst_is_gl_memory_egl`, `gst_gl_memory_egl_get_image`, `gst_gl_memory_egl_get_display`.  
  - Allocation/create/destroy callbacks integrating EGL image creation or wrapped GPU-handle attach (`glEGLImageTargetTexture2D`).  
  - One-time allocator registration in `gst_gl_memory_egl_init_once()`.
- **Dependencies:** GL memory allocator framework, EGL image helpers, GL function table, context EGL internals.
- **Integration role:** Memory abstraction used by GL pipelines to manage EGLImage-backed textures safely.
- **Risks:**  
  - Requires extension/function availability (`EGL_KHR_image_base`, `glEGLImageTargetTexture2D`).  
  - Copy is unsupported (`_gl_mem_copy` returns NULL), so callers must avoid generic copy assumptions.
- **Study notes:** Key point where allocator semantics meet real EGL resource lifetime.

## `.../egl/gstglmemoryegl.h`
- **Purpose:** Public definitions for `GstGLMemoryEGL` and its allocator.
- **Important symbols/config:** Allocator type/macros, memory struct, API for init/type checks/image/display access, deprecated legacy `GST_TYPE_GL_MEMORY_EGL`.
- **Dependencies:** `gstglmemory.h`, `gsteglimage.h`, `gstgldisplay_egl.h`.
- **Integration role:** Public contract for plugins/components that need EGL-image-backed GL memory.
- **Risks:** Deprecated type still present; mixed old/new usage can confuse integration.
- **Study notes:** Start here for allocator API, then inspect `.c` for behavior limits.

