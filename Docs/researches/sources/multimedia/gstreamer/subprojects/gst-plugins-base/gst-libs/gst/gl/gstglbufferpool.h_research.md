# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglbufferpool.h

Source group: `group-024745-1542a3b3f4fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `gl-prelude.h`
- **Purpose:** Defines export/import and deprecation macros for the `gst-gl` public ABI.
- **Important symbols/configuration:** `GST_GL_API`, `GST_GL_DEPRECATED`, `GST_GL_DEPRECATED_FOR(f)`, `BUILDING_GST_GL`, `GST_DISABLE_DEPRECATED`.
- **Dependencies:** `gst/gst.h` (and transitively `GST_API_EXPORT/IMPORT` from build config).
- **Integration role:** Included by GL public headers so symbols are correctly exported on shared-library builds.
- **Risks:** Wrong `BUILDING_GST_GL` or deprecation flags can silently break ABI visibility or warnings behavior.
- **Study notes:** This is a standard prelude pattern; check this first when API symbols appear “missing” at link/load time.

## `gl.h`
- **Purpose:** Umbrella include for the full `gst/gl` API surface.
- **Important symbols/configuration:** No logic; curated include ordering for GL types, context, memory, buffer pool, filters, mixers, etc.
- **Dependencies:** All listed `gst/gl/*` headers.
- **Integration role:** Main entry header for users/plugins wanting broad GL functionality.
- **Risks:** Include bloat and compile-time coupling; any header break propagates widely.
- **Study notes:** Use this as a map of module boundaries in `gst-libs/gst/gl`.

## `gl_mkenum.py`
- **Purpose:** Wrapper around `glib-mkenums` to generate GL enum type `.h/.c` files with controlled templates.
- **Important symbols/configuration:** `h_array`, `c_array` template fragments; command parsing until `glib-mkenums(.exe)`; output selected by extension.
- **Dependencies:** Python3, `subprocess`, `glib-mkenums`.
- **Integration role:** Build-time codegen used by Meson to produce enum GType registration code.
- **Risks:** Fragile argv parsing contract; assumes output extension decides template; no robust stderr handling.
- **Study notes:** If enum type macros/functions are missing, inspect build invocation and this script’s argument slicing.

## `gstgl_enums.h`
- **Purpose:** Defines GL-related shared enums (here: texture targets).
- **Important symbols/configuration:** `GstGLTextureTarget` with `NONE`, `2D`, `RECTANGLE`, `EXTERNAL_OES`.
- **Dependencies:** None besides standard C headers from includers.
- **Integration role:** Shared semantic type for caps/features and texture target negotiation.
- **Risks:** Enum expansion must remain ABI-compatible; target names must match conversion utilities elsewhere.
- **Study notes:** Cross-reference with texture-target string conversion helpers and caps fields.

## `gstgl_fwd.h`
- **Purpose:** Forward declarations for most GL structs/classes plus autoptr cleanup definitions.
- **Important symbols/configuration:** Many `typedef struct _...`; includes `gstgl_enums.h`; `G_DEFINE_AUTOPTR_CLEANUP_FUNC(...)`.
- **Dependencies:** `gst/gst.h`, `gstglapi.h`.
- **Integration role:** Reduces include cycles and compile dependencies for users needing pointers/types only.
- **Risks:** Forward declarations can drift from real class names; autoptr macros require compatible lifetime semantics.
- **Study notes:** Good first include when writing new headers that should avoid heavy GL includes.

## `gstglapi.c`
- **Purpose:** String↔bitmask conversion helpers for `GstGLAPI` and `GstGLPlatform`.
- **Important symbols/configuration:** `gst_gl_api_to_string/from_string`, `gst_gl_platform_to_string/from_string`.
- **Dependencies:** GLib string utilities, GStreamer logging/error macros, constants from `gstglapi.h`.
- **Integration role:** Used in parsing config/caps/env and diagnostics for API/platform compatibility checks.
- **Risks:** Parser uses prefix scans (`g_strstr_len` with fixed lengths) and manual pointer advancing; malformed tokens may produce partial parses with logged error.
- **Study notes:** Behavior for empty/null inputs is intentionally permissive (`ANY`); confirm this in policy-sensitive code.

## `gstglapi.h`
- **Purpose:** Public definition of GL API/platform bitmask enums and conversion API.
- **Important symbols/configuration:** `GstGLAPI`, `GstGLPlatform`, name macros (`*_NAME`), conversion function declarations.
- **Dependencies:** `gstglconfig.h`, `gl-prelude.h`, `gst/gst.h`.
- **Integration role:** Core compatibility contract used by context filtering, negotiation, and error reporting.
- **Risks:** Bit assignments are ABI/signature-critical; `ANY = G_MAXUINT32` means new flags auto-match unless code masks explicitly.
- **Study notes:** `OPENGL` vs `OPENGL3` split is meaningful in context compatibility checks.

## `gstglbasefilter.c`
- **Purpose:** Abstract `GstBaseTransform` subclass managing GL context lifecycle for filter elements.
- **Important symbols/configuration:** `GstGLBaseFilterPrivate`, `context_lock`, context query/set handlers, `gl_start/gl_stop/gl_set_caps` dispatch, `supported_gl_api`.
- **Dependencies:** `gst/base`, `gst/video`, `gst/gl/gl.h`, private GL utils/query/context helpers.
- **Integration role:** Reusable base for GL transform elements; ensures GL work runs on context thread and context exists during allocation/caps phases.
- **Risks:** Concurrency is complex (intentional lock drop around context queries); subclass `gl_set_caps`/start failures convert to element errors; context replacement midstream requires careful re-init.
- **Study notes:** Key path is `decide_allocation()` → find/ensure context → GL-thread `gl_set_caps`; study this before debugging GL negotiation failures.

## `gstglbasefilter.h`
- **Purpose:** Public class/instance API for GL base filter.
- **Important symbols/configuration:** `GstGLBaseFilter` fields (`display/context/in_caps/out_caps`), vfuncs (`gl_start`, `gl_stop`, `gl_set_caps`), helpers `find_gl_context`, `get_gl_context`.
- **Dependencies:** `gstbasetransform.h`, `gstgl_fwd.h`.
- **Integration role:** Subclass contract for GL filter implementations.
- **Risks:** Public struct fields expose mutable state; subclasses must respect threading/GL-thread requirements implied by `.c`.
- **Study notes:** `supported_gl_api` is the primary compatibility gate for subclass authors.

## `gstglbasememory.c`
- **Purpose:** Abstract GL memory/allocator base implementing thread-safe map/unmap/copy/free patterns with GL-context execution.
- **Important symbols/configuration:** `gst_gl_base_memory_init`, allocator class defaults (`create/map/unmap/copy/destroy`), map state (`map_flags/map_count/gl_map_count`), transfer flags, allocation params boxed type helpers.
- **Dependencies:** GL context/query internals, GstMemory/GstAllocator base, GLib threading/once.
- **Integration role:** Foundation used by concrete GL memory types (`GstGLBuffer`, textures/PBO memory classes).
- **Risks:** Map-flag assertions are strict; state rollback on map failure is critical; any subclass not overriding required vfuncs hits runtime criticals.
- **Study notes:** Understand transfer flag transitions (`NEED_UPLOAD`/`NEED_DOWNLOAD`) to reason about CPU↔GPU coherency.

## `gstglbasememory.h`
- **Purpose:** Public API/types for GL base memory and allocation params.
- **Important symbols/configuration:** `GstGLBaseMemory`, `GstGLBaseMemoryAllocator(Class)`, `GST_MAP_GL`, transfer/error enums, `GstGLAllocationParams` and alloc flags.
- **Dependencies:** `gst/gst.h`, allocator/memory headers, `gstgl_fwd.h`, later `gstglconfig.h` and `gstglformat.h`.
- **Integration role:** Contract for implementing custom GL-backed memory allocators and interop with buffer pools.
- **Risks:** Deprecated type macros still present (compat burden); final include guard comment mismatches filename (`_GST_GL_BUFFER_H_`) but functional guard is correct.
- **Study notes:** `GST_MAP_GL` semantics are central: read/write interpreted in GL domain, not plain sysmem domain.

## `gstglbasemixer.c`
- **Purpose:** Abstract `GstVideoAggregator`-based GL mixer base class with context lifecycle management.
- **Important symbols/configuration:** `GstGLBaseMixerPrivate`, `GstGLBaseMixerPad` type, context queries (`src_query/sink_query`), activation, `gl_start/gl_stop`, `supported_gl_api`.
- **Dependencies:** `gst/video` aggregator API, `gst/gl/gl.h`, GL context/query utilities.
- **Integration role:** Reusable parent for multi-input GL compositors/mixers.
- **Risks:** Similar lock-drop context-query pattern as base filter; activation/state transitions must keep display/context coherent; potential double-semicolon style artifacts indicate low-risk cleanup debt.
- **Study notes:** For mixer debugging, inspect `_get_gl_context_unlocked()` and `set_context()` display-switch branch first.

## `gstglbasemixer.h`
- **Purpose:** Public API for GL base mixer and mixer pad classes.
- **Important symbols/configuration:** `GstGLBaseMixerPad`, `GstGLBaseMixer`, class vfuncs (`gl_start/gl_stop`), `supported_gl_api`, `get_gl_context`.
- **Dependencies:** `gstvideoaggregator.h`, `gstglcontext.h`.
- **Integration role:** Subclass interface for GL aggregating elements.
- **Risks:** Public `display/context` pointers again require subclass discipline around thread safety.
- **Study notes:** Since-tagged as 1.24; useful when tracking API availability by GStreamer version.

## `gstglbasesrc.c`
- **Purpose:** Abstract `GstPushSrc` for producing GL-backed video frames with context-safe fill callbacks.
- **Important symbols/configuration:** property `timestamp-offset`; vfunc pipeline (`gl_start/gl_stop/fill_gl_memory`); frame timing counters (`accum_rtime`, `n_frames`); allocation setup with `GstGLBufferPool`.
- **Dependencies:** `gst/base`, `gst/video`, `gst/gl/gl.h`, i18n for user-facing errors.
- **Integration role:** Base for GL generators/sources that render into `GstGLMemory`.
- **Risks:** Negotiation/context checks are strict (`NOT_NEGOTIATED` fast-fail); timing math depends on FPS correctness; context replacement triggers reconfigure and can race if subclass state isn’t robust.
- **Study notes:** Main production path is `fill()` mapping buffer with `GST_MAP_GL`, invoking GL-thread fill, then stamping timestamps/offsets.

## `gstglbasesrc.h`
- **Purpose:** Public class/instance contract for GL base source elements.
- **Important symbols/configuration:** instance fields (`display/context/out_info/out_caps/running_time`), class vfuncs (`gl_start/gl_stop/fill_gl_memory`), `supported_gl_api`.
- **Dependencies:** `gstpushsrc.h`, `gstgl_fwd.h`.
- **Integration role:** Subclassing API for custom GL video sources.
- **Risks:** Exposed mutable fields can be misused outside locks; subclasses must keep GL work in context thread.
- **Study notes:** `gst_gl_base_src_get_gl_context()` (since 1.28) is the safe accessor for external code.

## `gstglbuffer.c`
- **Purpose:** Concrete `GstGLBaseMemory` implementation for OpenGL buffer objects plus allocator registration.
- **Important symbols/configuration:** GL buffer create/map/unmap/copy/destroy functions; buffer-storage path (`BufferStorage`, persistent mapping flags); allocation params type (`GstGLBufferAllocationParams`); global allocator init/register.
- **Dependencies:** GL vtable (`GstGLFuncs`), `gstglbasememory`, context utilities.
- **Integration role:** Provides `memory:GLBuffer` backing memory for GPU buffer workflows.
- **Risks:** CPU/GL coherency path differs by API capabilities; persistent mapping branch sensitive to map-count logic; fallback memcpy can be expensive.
- **Study notes:** `gst_gl_buffer_copy_buffer_sub_data()` shows preferred GPU-side copy when `CopyBufferSubData` exists.

## `gstglbuffer.h`
- **Purpose:** Public types/macros for GL buffer memory and allocator.
- **Important symbols/configuration:** `GstGLBuffer`, `GstGLBufferAllocator`, `GstGLBufferAllocationParams`, flags and allocator names.
- **Dependencies:** `gstglbasememory.h`.
- **Integration role:** API surface for clients/allocators creating GL buffer allocations.
- **Risks:** `GST_IS_GL_BUFFER_ALLOCATOR(obj)` macro references `GST_TYPE_GL_ALLOCATOR` (not `GST_TYPE_GL_BUFFER_ALLOCATOR`), likely a typo/bug and a correctness hazard for type checks.
- **Study notes:** Deprecated `GST_TYPE_GL_BUFFER` retained for compatibility; prefer allocator/type APIs instead.

## `gstglbufferpool.c`
- **Purpose:** GL-aware `GstBufferPool` for allocating buffers containing GL memory/textures with optional sync/video meta.
- **Important symbols/configuration:** config parsing (`gst_gl_buffer_pool_set_config`), options list (`VIDEO_META`, `GL_SYNC_META`, alignment, texture-target options), delayed-release queue via `gl-min-free-queue-size`.
- **Dependencies:** `gstglmemory`, `gstglsyncmeta`, video info/alignment APIs, GL allocation params helpers.
- **Integration role:** Central allocator for negotiated GL video buffers in filters/sources/mixers.
- **Risks:** Misconfigured allocator type rejected; conflicting texture-target options only warn + return partial failure; free-queue depth tuning impacts memory pressure vs GPU safety.
- **Study notes:** Recomputes plane offsets/size explicitly for GL packing; this is critical for multi-plane format correctness.

## `gstglbufferpool.h`
- **Purpose:** Public API for GL buffer pool type and config helpers.
- **Important symbols/configuration:** `gst_gl_buffer_pool_new`, get/set GL allocation params on pool config, get/set min free queue size.
- **Dependencies:** video meta/pool headers, `gstglbasememory.h`.
- **Integration role:** External entry points for downstream elements to request/tune GL buffer allocation behavior.
- **Risks:** Config helpers rely on string keys (`"gl-allocation-params"`, `"gl-min-free-queue-size"`), so cross-module key consistency is required.
- **Study notes:** Use these helpers instead of raw `GstStructure` access to keep ABI-safe typing.

