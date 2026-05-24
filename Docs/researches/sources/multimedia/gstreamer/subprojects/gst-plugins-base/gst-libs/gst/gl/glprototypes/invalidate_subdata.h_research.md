# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/glprototypes/invalidate_subdata.h

Source group: `group-024757-ffbd1f751025`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `README`
- **Purpose:** Documents the macro-driven prototype system used by `glprototypes/*` to declare GL/GLES capability groups and function lists.
- **Important symbols/config:** `GST_GL_EXT_BEGIN` metadata fields (`name`, GL/GLES minimum versions, API flags, extension suffix list, extension name list); note suffix mapping supports `suffix:function_suffix` via `:`.
- **Dependencies:** Assumes downstream code defines expansion macros and API flag constants (`GST_GL_API_*`).
- **Integration role:** Contract/spec for all other prototype headers; explains how one source list is multi-included to generate different outputs (tables, declarations, loaders).
- **Risks:** Mis-specified version/extension metadata can silently break runtime resolution; suffix rules are subtle and easy to misuse.
- **Study notes:** This file is the key to interpreting every `GST_GL_EXT_BEGIN/END` block in the directory.

### `all_functions.h`
- **Purpose:** Aggregator include that pulls all function-category prototype headers into one manifest.
- **Important symbols/config:** Ordered includes: `base.h`, `blending.h`, `eglimage.h`, `fbo.h`, `fixedfunction.h`, `gles.h`, `opengl.h`, `shaders.h`, `debug.h`, `vao.h`, `sync.h`, `buffers.h`, `query.h`, `buffer_storage.h`, `invalidate_subdata.h`.
- **Dependencies:** Depends on each included header using the macro protocol from `README`.
- **Integration role:** Single include-point for codegen/loader passes to ensure full symbol coverage.
- **Risks:** Include order can matter for generated structures if macro-expansion logic is order-sensitive.
- **Study notes:** Treat this as the canonical inventory of GL symbol groups supported by this subsystem.

### `base.h`
- **Purpose:** Defines baseline/core GL/GLES functions and foundational feature groups (textures, VBOs, mapping, multitexture, GL3 helpers).
- **Important symbols/config:** Groups: `core`, `texture_3d`, `only_in_both_gles_and_gl_1_3`, `only_in_both_gles_and_gl_1_5`, `vbos`, `multitexture_part0`, `map_vbos`, `unmap_buffer`, `gl3`.
- **Dependencies:** GL scalar/pointer types (`GLsizeiptr`, `GLintptr`) and API flags; extension suffix logic (`ARB`, `OES`).
- **Integration role:** Provides the minimum usable rendering/data-path entry points used broadly across GL elements.
- **Risks:** API differences for buffer mapping (`MapBuffer` unavailable in GLES core) are explicitly split; wrong capability gating here can cause hard runtime faults.
- **Study notes:** Start here to understand the “always needed” vs “conditionally loaded” split.

### `blending.h`
- **Purpose:** Declares blending/stencil-separate APIs across GL/GLES2.
- **Important symbols/config:** Groups: `blending`, `blend_func_separate`, `blend_equation_separate`, `two_point_zero_api`.
- **Dependencies:** Requires GL 1.2+/2.0+ or GLES2 depending on group; optional `EXT` extension fallback for separate blend funcs/equations.
- **Integration role:** Supports compositor-style blending behavior and modern stencil controls.
- **Risks:** Optionality means callers must check feature group availability before using separate blend paths.
- **Study notes:** Distinguish base blend ops from optional separate RGB/alpha equations for correctness/perf tuning.

### `buffer_storage.h`
- **Purpose:** Adds immutable buffer storage and mapped-range flush APIs.
- **Important symbols/config:** `buffer_storage` (`BufferStorage`) with `EXT` and `ARB:` suffix handling; `flush_mapped` (`FlushMappedBufferRange`).
- **Dependencies:** Relies on GL 4.4 core or extension; GLES availability marked via extension path.
- **Integration role:** Enables persistent/immutable buffer strategies and explicit mapped-range synchronization.
- **Risks:** Extension suffix quirk (`ARB` no function suffix) is explicitly encoded; wrong loader mapping can miss valid drivers.
- **Study notes:** Important for high-throughput upload paths and modern buffer lifetime design.

### `buffers.h`
- **Purpose:** Declares buffer copy/readback helpers beyond base VBO calls.
- **Important symbols/config:** `buffer_copy_sub_data` (`CopyBufferSubData`), `get_buffer_sub_data` (`GetBufferSubData`).
- **Dependencies:** GL3/GLES3+ for copy; GL3-only for `GetBufferSubData`.
- **Integration role:** Used for GPU-GPU buffer transfer and CPU readback utilities.
- **Risks:** Readback API not available on GLES path; portability requires fallback handling.
- **Study notes:** Pair with `base.h` VBO functions to map full buffer manipulation capability.

### `debug.h`
- **Purpose:** Declares debug callback/message APIs and marker extensions.
- **Important symbols/config:** Groups: `debug`, `khr_debug`, `ext_debug_marker`, `gremedy_string_marker`; callback type uses `GST_GL_DEBUG_PROC`.
- **Dependencies:** Depends on compat typedefs (`gchar`, `gpointer`) and debug proc typedef resolution in compat headers.
- **Integration role:** Enables runtime GL diagnostics, labeling, and debug markers for tooling/profilers.
- **Risks:** Vendor/extension fragmentation is high; mismatched callback signatures are a potential ABI hazard.
- **Study notes:** Understand precedence between core/KHR/ARB variants and fallback marker extensions.

### `eglimage.h`
- **Purpose:** Exposes `GL_OES_EGL_image` interop entry points.
- **Important symbols/config:** Group `EGL_image`; functions `EGLImageTargetTexture2D`, `EGLImageTargetRenderbufferStorage`.
- **Dependencies:** Requires `GLeglImageOES` typedef (provided via compat if absent).
- **Integration role:** Critical bridge for zero-copy interop with EGL images in multimedia pipelines.
- **Risks:** API flagged `GST_GL_API_NONE` with extension-only discovery; missing extension must be handled cleanly.
- **Study notes:** Key for dmabuf/foreign-surface import paths.

### `fbo.h`
- **Purpose:** Declares framebuffer/renderbuffer/offscreen and related ops.
- **Important symbols/config:** Groups: `offscreen`, `offscreen_blit`, `framebuffer_discard`, `read_buffer`, `draw_buffers`; ARB no-suffix quirk called out.
- **Dependencies:** GL/GLES2 core levels and extension fallbacks (`EXT`, `OES`, `ANGLE`, `NV`, `ATI`, `ARB`).
- **Integration role:** Core offscreen rendering infrastructure for texture processing, blits, MRT-like operations.
- **Risks:** Many driver-specific variants; attachment/read/draw buffer semantics differ across profiles.
- **Study notes:** One of the highest portability-risk headers due to extension diversity.

### `fixedfunction.h`
- **Purpose:** Declares fixed-function pipeline APIs (legacy GL / GLES1).
- **Important symbols/config:** Groups: `multitexture_part1`, `fixed_function_core`, `fixed_function_gl_only`.
- **Dependencies:** Limited to `GST_GL_API_OPENGL` and/or `GST_GL_API_GLES1`.
- **Integration role:** Supports legacy rendering paths and compatibility contexts.
- **Risks:** Deprecated/removed in modern core profiles; easy to accidentally rely on unavailable states in GLES2+/GL3 core.
- **Study notes:** Useful for understanding backward-compat branches and technical debt areas.

### `gles.h`
- **Purpose:** Declares GLES-specific deltas and GLES-only extension APIs.
- **Important symbols/config:** `only_in_both_gles` (`DepthRangef`, `ClearDepthf`), `only_in_gles1` (`ClipPlanef`), `gles2_only_api` (shader compiler/binary precision funcs), `IMG_multisampled_render_to_texture`.
- **Dependencies:** GLES version gating and optional `ES2_compatibility` extension for non-GLES contexts.
- **Integration role:** Normalizes GLES-only behavior in shared GL abstraction.
- **Risks:** Some groups are extension-only and non-portable (`IMG_*`); binary shader paths are driver-sensitive.
- **Study notes:** Distinguish mandatory GLES core deltas from optional IMG/vendor features.

### `gstgl_compat.h`
- **Purpose:** Compatibility typedef/header glue when platform GL headers omit modern types.
- **Important symbols/config:** Conditional typedefs for `GLeglImageOES`, `GLchar`, `GLsizeiptr`, `GLintptr`, `GLsync`, `GLuint64`, `GLint64`; `GST_GL_DEBUG_PROC` resolution hierarchy (`GLDEBUGPROC`, `...ARB`, `...KHR`, fallback typedef).
- **Dependencies:** `gst/gl/gstglconfig.h`, GLib types (`gpointer`, `gchar`, integer typedefs), `ptrdiff_t`.
- **Integration role:** Prevents compile-time breakage across heterogeneous GL header environments.
- **Risks:** ABI/signature mismatch if platform macros inaccurately describe available types.
- **Study notes:** Central header for portability assumptions; review when adding any new GL type usage.

### `gstgl_gles2compat.h`
- **Purpose:** Defines GLES2 compatibility constants where missing.
- **Important symbols/config:** Macro fallbacks for `GL_RGB16`, `GL_RGB8`, `GL_COLOR_ATTACHMENT1/2/3`, `GL_TEXTURE_ENV`, `GL_TEXTURE_ENV_MODE`, `GL_DEPTH24_STENCIL8`.
- **Dependencies:** GLib only; no function prototypes.
- **Integration role:** Allows code to compile against narrower GLES2 headers while using common symbolic constants.
- **Risks:** Some values are marked effectively unsupported placeholders (`GL_TEXTURE_ENV*` -> `0`), which can hide runtime invalid-use issues.
- **Study notes:** Treat these as compile-time shims, not proof of runtime feature support.

### `invalidate_subdata.h`
- **Purpose:** Declares invalidation APIs for framebuffer/texture/buffer subregions.
- **Important symbols/config:** Groups: `invalidate_subdata` (includes GLES3 path), `invalidate_subdata_no_gles` (GL-only texture/buffer invalidation).
- **Dependencies:** GL 4.3 / GLES 3.0 core or ARB extension (`invalidate_subdata`).
- **Integration role:** Performance hint path to reduce bandwidth/resolve costs in transient render targets/buffers.
- **Risks:** Invalidation semantics are advisory; overuse/misuse may cause undefined assumptions in higher layers.
- **Study notes:** Useful optimization feature, but must always be optional and correctness-neutral.

### `opengl.h`
- **Purpose:** Declares desktop-GL-only APIs not present in GLES.
- **Important symbols/config:** `only_in_big_gl` (`GetTexImage`, `DepthRange`, `DrawBuffer`, `ClearDepth`), `only_in_big_gl_compat` (`ClipPlane`).
- **Dependencies:** `GST_GL_API_OPENGL` / `GST_GL_API_OPENGL3`; explicitly excludes GLES.
- **Integration role:** Enables richer readback/state controls for desktop paths.
- **Risks:** Easy portability trap if called without API/profile checks.
- **Study notes:** Separate double-precision and compatibility-profile calls are key distinction points.

### `query.h`
- **Purpose:** Declares timer query and query object APIs.
- **Important symbols/config:** Group `timer_query`; includes full lifecycle (`GenQueries`/`BeginQuery`/`EndQuery`) and 64-bit result retrieval.
- **Dependencies:** GL3 path plus extension names (`ARB`, `ANGLE`, `EXT`) and `GLint64`/`GLuint64` compat typedefs.
- **Integration role:** GPU timing/profiling and asynchronous query support for performance instrumentation.
- **Risks:** Result availability/polling behavior differs by driver; stalls possible if queried synchronously.
- **Study notes:** Combine with sync/debug features for robust profiling and diagnostics.

### `shaders.h`
- **Purpose:** Comprehensive shader/program API prototype sets across GLSL core, ARB legacy extensions, vertex attrib APIs, and matrix/uniform expansions.
- **Important symbols/config:** Major groups: `shaders_glsl_2_only`, `shader_objects_or_gl2`, `vertex_shaders`, legacy `shader_objects`, `arbfp`, `shaders_2_1`, `bind_frag_data`.
- **Dependencies:** GL/GLES2 core plus ARB extension fallback naming; `GLchar`/GL types from compat.
- **Integration role:** Central programmable-pipeline function surface for compilation, linking, uniforms, attributes, and legacy compatibility.
- **Risks:** Large surface + mixed legacy/current APIs increases misuse risk (e.g., object-style ARB vs core program APIs).
- **Study notes:** Separate “modern core paths” from “legacy extension compatibility” when tracing call sites.

### `sync.h`
- **Purpose:** Declares fence/sync object APIs for GPU-CPU and GPU-GPU synchronization.
- **Important symbols/config:** Group `sync`; functions `FenceSync`, `ClientWaitSync`, `WaitSync`, `GetSynciv`, etc.
- **Dependencies:** GL 3.2 / GLES3 core or `APPLE` sync extension; needs `GLsync` and `GLuint64` compat typedefs.
- **Integration role:** Coordinates asynchronous resource usage and pipeline hazard management.
- **Risks:** Bad timeout/wait strategy can stall render threads; cross-driver behavior differences around flush/wait semantics.
- **Study notes:** Essential companion to mapped buffers and query APIs for non-blocking pipelines.

### `vao.h`
- **Purpose:** Declares vertex array object lifecycle/bind APIs.
- **Important symbols/config:** Group `vao`; functions `GenVertexArrays`, `BindVertexArray`, `DeleteVertexArrays`, `IsVertexArray`.
- **Dependencies:** GL3/GLES3 core with `ARB`/`OES` extension fallback.
- **Integration role:** Encapsulates vertex attribute state for faster draw setup and cleaner state management.
- **Risks:** VAO availability varies in older contexts; code must fallback when absent.
- **Study notes:** Common performance/organization primitive; pair with `vertex_shaders` and `vbos` groups.

