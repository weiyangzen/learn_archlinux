# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglfeature_private.h

Source group: `group-024747-468c154e9717`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstgldisplay.c`
- **Purpose:** Implements `GstGLDisplay`, the window-system/display abstraction and lifecycle core for GL contexts/windows.
- **Important symbols/configuration:** `gst_gl_display_new_with_type()`, `gst_gl_display_new()`, `gst_gl_display_type_from_environment()` (`GST_GL_WINDOW` parsing), `CREATE_CONTEXT` signal, `gst_gl_display_ensure_context()`, internal `windows`/`contexts` tracking.
- **Dependencies:** GLib threading (`GThread`, `GMainLoop`, `GMutex`, `GCond`), GObject, GstContext APIs, backend-specific display constructors (X11/Wayland/EGL/etc via compile flags).
- **Integration role:** Central rendezvous object propagated through `GstContext` (`GST_GL_DISPLAY_CONTEXT_TYPE`) so elements share one display and compatible contexts.
- **Risks:** Thread/lock contract is strict (several APIs require object lock held); context-per-thread collision handling can fail `add_context`; backend fallback may produce dummy displays that defer real compatibility failures.
- **Study notes:** Event thread owns a private `GMainContext`; dispose waits via condition variable (not `g_thread_join`) to avoid ref-loss hazards; contexts are weak-ref tracked and dead entries are pruned opportunistically.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstgldisplay.h`
- **Purpose:** Public type/ABI surface for `GstGLDisplay`.
- **Important symbols/configuration:** `GstGLDisplayType` bitmask enum (X11/Wayland/EGL/EGL_DEVICE/EGL_SURFACELESS/etc), `gst_gl_display_lock/unlock`, context/window APIs, `GST_GL_DISPLAY_CONTEXT_TYPE`.
- **Dependencies:** Forward GL types (`gstgl_fwd.h`), GstObject, GThread/GList-visible fields.
- **Integration role:** Defines the contract subclasses and GL elements use for display creation, context creation, and window retrieval.
- **Risks:** Struct exposes protected fields (`windows`, main loop pointers); misuse outside helper APIs can violate locking assumptions.
- **Study notes:** API documents versioned additions (`Since` tags); `find_window` is deprecated in favor of `retrieve_window` (ref semantics differ).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglfeature.c`
- **Purpose:** Runtime GL feature detection and function-pointer population in `GstGLFuncs`.
- **Important symbols/configuration:** `gst_gl_check_extension()`, `_gst_gl_feature_check()`, `_gst_gl_feature_check_ext_functions()`, macro-generated feature tables from `glprototypes/all_functions.h`.
- **Dependencies:** `GstGLContext` version/feature checks, proc-address lookup, private feature metadata.
- **Integration role:** Initializes context vtable entries so later GL code can branch on function pointer availability instead of rechecking extensions each call.
- **Risks:** Extension-name matching depends on exact token parsing; if core-path lookup fails it retries extension suffixes, but unresolved symbols are nulled wholesale per feature.
- **Study notes:** Supports namespace/suffix remapping (`"EXT:ARB"` style) and driver prefix composition (`GL_<namespace>_<ext>`).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglfeature.h`
- **Purpose:** Public minimal feature helpers.
- **Important symbols/configuration:** `GST_GL_CHECK_GL_VERSION` macro and `gst_gl_check_extension()`.
- **Dependencies:** Core GStreamer and GL forward declarations.
- **Integration role:** Shared lightweight utility header used by GL components that need basic extension/version checks.
- **Risks:** Macro is purely numeric comparison; caller must pass coherent major/minor pairs.
- **Study notes:** Public API is intentionally small; most feature machinery is private/internal.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglfeature_private.h`
- **Purpose:** Internal schema for feature metadata and check entry points.
- **Important symbols/configuration:** `GstGLFeatureFunction`, `GstGLFeatureData`, `_gst_gl_feature_check*()` declarations.
- **Dependencies:** `GstGLAPI`, `GstGLContext`, GL function-table offsets.
- **Integration role:** Bridges generated prototype metadata to runtime loader logic in `gstglfeature.c`.
- **Risks:** Offset-based writes into `GstGLFuncs` are sensitive to struct/prototype table consistency.
- **Study notes:** Namespaces and extension names are NUL-separated lists, allowing compact multi-alias probing.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglfilter.c`
- **Purpose:** Implements `GstGLFilter`, a `GstGLBaseFilter`/`GstBaseTransform` helper for RGBA texture-based filters.
- **Important symbols/configuration:** RGBA pad templates with `memory:GLMemory`, caps transform/fixation logic, `gst_gl_filter_transform()`, FBO setup (`gst_gl_filter_gl_set_caps()`), shader/fullscreen-quad helpers.
- **Dependencies:** GstVideoInfo/caps negotiation, GstGLContext thread marshalling, GstGLFramebuffer, GstGLMemory, sync meta.
- **Integration role:** Common base for many GL effects: handles allocation negotiation, GL-thread execution, and boilerplate draw pipeline so subclasses focus on filter logic.
- **Risks:** Caps fixate path is complex and overflow-prone (handled with error branches); subclass must provide valid `filter` or `filter_texture`; wrong texture-target in caps causes negotiation failure.
- **Study notes:** Adds parent-buffer meta to output to keep input alive for async GPU work; lazily creates VAO/VBO/IBO for fullscreen quad rendering.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglfilter.h`
- **Purpose:** Public class/instance definitions and helper APIs for `GstGLFilter`.
- **Important symbols/configuration:** `GstGLFilterRenderFunc`, instance fields (`in_info`, `out_info`, targets, `fbo`), class vfuncs (`filter`, `filter_texture`, `init_fbo`, `transform_internal_caps`).
- **Dependencies:** `gst/gl/gl.h`, video types.
- **Integration role:** Subclass contract for implementing GL filters with minimal duplicate plumbing.
- **Risks:** Public struct fields are mutable by subclasses; invalid state (e.g., stale shader/attribute locs) can break rendering.
- **Study notes:** API exposes utility rendering methods (`render_to_target`, `draw_fullscreen_quad`, shader path) to standardize filter implementations.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglformat.c`
- **Purpose:** Conversion/utility layer between GStreamer video formats and GL formats/targets/swizzles/support checks.
- **Important symbols/configuration:** `gst_gl_format_from_video_info()`, `gst_gl_sized_gl_format_from_gl_format_type()`, `gst_gl_format_type_from_sized_gl_format()`, `gst_gl_video_format_swizzle()`, `gst_gl_format_is_supported()`, target string/enum/GL mapping helpers.
- **Dependencies:** `GstGLContext` feature/version checks, `GstVideoFormatInfo`.
- **Integration role:** Canonical mapping used by allocators, upload/download paths, and shader sampling logic.
- **Risks:** Unknown formats hit `g_assert_not_reached()`/critical paths; compatibility depends on extension probing (`texture_rg`, norm16, packed depth/stencil).
- **Study notes:** Handles modern high-bit-depth and multi-planar formats; provides swizzle inversion utility for reverse mapping.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglformat.h`
- **Purpose:** Public GL format/texture-target enum/macros and function declarations.
- **Important symbols/configuration:** `GstGLFormat` enum values, texture-target strings, buffer-pool option strings, mapping/support/swizzle APIs.
- **Dependencies:** GL forward types and `gst/video/video.h`.
- **Integration role:** Shared ABI for all GL memory, pool, and filter code that negotiates texture targets/formats.
- **Risks:** Enum values mirror GL constants; portability assumes consistent constant definitions.
- **Study notes:** Header centralizes capability-neutral identifiers, with runtime support checks delegated to `.c`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglframebuffer.c`
- **Purpose:** Implements `GstGLFramebuffer`, wrapping FBO creation, attachments, draw-to-texture flow, and status checks.
- **Important symbols/configuration:** `gst_gl_framebuffer_new*()`, `gst_gl_framebuffer_attach()`, `gst_gl_framebuffer_draw_to_texture()`, `gst_gl_context_check_framebuffer_status()`, effective dimension tracking.
- **Dependencies:** `GstGLContext`, `GstGLMemory`, `GstGLRenderbuffer`, GL vtable calls.
- **Integration role:** Core rendering primitive used by filters and copy paths to route drawing output into textures.
- **Risks:** Strict same-current-context requirement; incomplete/unsupported FBO states are only surfaced when GL debug checks are enabled; attachment replacement must maintain correct dimension assumptions.
- **Study notes:** Attachments are ref-counted in a `GArray`; effective width/height is min across attachments, shaping viewport in draw helpers.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglframebuffer.h`
- **Purpose:** Public API/type declarations for framebuffer wrapper.
- **Important symbols/configuration:** `GstGLFramebuffer`, `GstGLFramebufferFunc`, create/bind/attach/check/draw/get-id APIs.
- **Dependencies:** GL forward declarations and GstObject.
- **Integration role:** Stable entry points for higher-level GL components to manage FBO-backed rendering.
- **Risks:** API allows arbitrary `attachment_point`; runtime checks guard validity only in implementation.
- **Study notes:** Includes `G_DEFINE_AUTOPTR_CLEANUP_FUNC` for convenient scoped unref in modern C usage.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglfuncs.h`
- **Purpose:** Platform-conditional GL/GLES header inclusion and `GstGLFuncs` function-table definition.
- **Important symbols/configuration:** compile-time gates (`GST_GL_HAVE_GLES2`, `GST_GL_HAVE_OPENGL`, platform-specific include branches), `GSTGLAPI` calling convention, macro expansion of `all_functions.h`.
- **Dependencies:** Build config (`gstglconfig.h`), system GL headers, generated prototype headers.
- **Integration role:** Fundamental ABI for indirect GL dispatch used by contexts and feature loader.
- **Risks:** Cross-platform header/macro ordering is fragile; mismatched prototypes vs runtime loader can corrupt function table usage.
- **Study notes:** Uses GCC diagnostic push/pop to tolerate redundant declarations from mixed GL header ecosystems.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglmemory.c`
- **Purpose:** Implements `GstGLMemory` allocator/type for GL textures with CPU/GL mapping, upload/download, copying, and buffer setup.
- **Important symbols/configuration:** allocator class hooks (`create/map/unmap/copy/destroy`), `gst_gl_memory_texsubimage()`, `gst_gl_memory_read_pixels()`, `gst_gl_memory_copy_teximage()`, `gst_gl_video_allocation_params_*`, `gst_gl_memory_setup_buffer()`.
- **Dependencies:** `GstGLBaseMemory`, `GstGLContext`, `GstGLFormat`, `GstVideoInfo`, framebuffer operations for read/copy.
- **Integration role:** Main texture-backed memory implementation behind `memory:GLMemory` caps and GL buffer pools.
- **Risks:** External OES textures are non-CPU-mappable/non-copyable in key paths; GLES format/readback constraints can fail downloads; alignment/unpack-length heuristics may degrade correctness on unusual strides.
- **Study notes:** Supports wrapping sysmem or existing GL handles; transfer flags (`NEED_UPLOAD`/`NEED_DOWNLOAD`) drive lazy synchronization between CPU buffers and GPU textures.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglmemory.h`
- **Purpose:** Public declarations for `GstGLMemory`, allocator types, video allocation params, and capability macros.
- **Important symbols/configuration:** `GST_CAPS_FEATURE_MEMORY_GL_MEMORY`, `GST_GL_MEMORY_VIDEO_FORMATS_STR`, `GstGLVideoAllocationParams`, allocator/type macros, copy/read/upload APIs, accessors.
- **Dependencies:** `gstglbasememory.h`, `gstglformat.h`, video types.
- **Integration role:** Public contract for allocators/pools/elements negotiating and manipulating GL-backed video memory.
- **Risks:** Extended format macro list is architecture-endianness-sensitive; deprecated miniobject types remain for compatibility.
- **Study notes:** `gst_gl_memory_allocator_get_default()` selection behavior (implemented in `.c`) is important for deciding PBO vs non-PBO allocator.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglmemorypbo.c`
- **Purpose:** Implements `GstGLMemoryPBO`, a `GstGLMemory` variant using pixel buffer objects for transfer optimization.
- **Important symbols/configuration:** PBO support macros (`CONTEXT_SUPPORTS_PBO_UPLOAD/DOWNLOAD`), custom map/unmap/copy hooks, `_read_pixels_to_pbo()`, `gst_gl_memory_pbo_copy_into_texture()`, `gst_gl_memory_pbo_{download,upload}_transfer()`.
- **Dependencies:** `GstGLBuffer`, `GstGLContext`, base GL memory routines (`texsubimage`, `read_pixels`, copy helpers).
- **Integration role:** Higher-performance transfer backend for contexts with sufficient GL/GLES support; registered as `GLMemoryPBO`.
- **Risks:** Feature-gated behavior is fragmented by API/version; some formats/targets (notably luminance on GLES paths, external OES) are unsupported; copy-reinterpret mode requires strict byte-size equivalence.
- **Study notes:** On create, may allocate auxiliary `GstGLBuffer` and stage wrapped data; map paths coordinate texture<->PBO<->CPU transitions transparently.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglmemorypbo.h`
- **Purpose:** Public type/API declarations for PBO-backed GL memory allocator and helpers.
- **Important symbols/configuration:** `GstGLMemoryPBO`, `GstGLMemoryPBOAllocator`, allocator name `GLMemoryPBO`, transfer/copy helper APIs.
- **Dependencies:** `gstglmemory.h`.
- **Integration role:** Exposes optional advanced allocator surface for components that want explicit PBO transfer control.
- **Risks:** Deprecated `GST_TYPE_GL_MEMORY_PBO` retained but marked as no-use.
- **Study notes:** API is intentionally thin; operational behavior is mostly inherited from base `GstGLMemory` plus overridden transfer semantics.

