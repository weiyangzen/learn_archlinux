# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglcontext_private.h

Source group: `group-024746-80bf43867f77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglcolorconvert.c`
- **Purpose**: Core GL shader-based video format/color-space converter (`GstGLColorConvert`) used by GL pipeline elements (notably `glcolorconvert`).
- **Important symbols/config**
  - Conversion lifecycle: `gst_gl_color_convert_set_caps()`, `_init_convert()`, `_do_convert()`, `_do_convert_draw()`, `gst_gl_color_convert_perform()`.
  - Capability negotiation helpers: `gst_gl_color_convert_transform_caps()`, `gst_gl_color_convert_fixate_caps()`, format scoring (`score_format_target`).
  - Shader templating: many `templ_*` fragment snippets + `shader_templ` struct + `_create_shader()`.
  - Color math: `Matrix4`, `convert_to_RGB()`, `convert_to_YUV()`, `matrix_RGB_to_YCbCr()`, `matrix_YCbCr_to_RGB()`.
  - GL API gates: `USING_OPENGL*`, `USING_GLES*`, checks for `DrawBuffers`, `texelFetch` availability.
- **Dependencies**
  - GStreamer video/caps/memory APIs, `GstGLContext`, `GstGLShader`, `GstGLFramebuffer`, `GstGLMemory`, `GstBufferPool`.
  - GLSL mangling internals via `gstglsl_private.h`.
- **Integration role**
  - Sits between caps negotiation and actual rendering conversion.
  - Handles passthrough, buffer allocation, multi-view handling, swizzle/bitdepth/chroma sampling setup, and synchronization meta.
- **Risks**
  - Very large format matrix and shader branching: regression risk when adding formats.
  - API/driver variability (`DrawBuffers`, rectangle/external textures, tiled formats).
  - Numeric edge cases in bit-depth scaling/chroma sampling.
  - Threading constraints (GL-thread execution via `gst_gl_context_thread_add`).
- **Study notes**
  - Best entry path: `set_caps` → `_init_convert` → `_create_shader` → `_do_convert_one_view` → `_do_convert_draw`.
  - Focus on how `ConvertInfo` is populated; it defines the entire shader/uniform behavior.
  - Note explicit comments marking known limitations (`FIXME`, e.g., chroma sampling fidelity).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglcolorconvert.h`
- **Purpose**: Public API/ABI for `GstGLColorConvert`.
- **Important symbols/config**
  - Type macros and opaque structs (`GstGLColorConvert`, class).
  - Supported format/caps macros: `GST_GL_COLOR_CONVERT_FORMATS`, `GST_GL_COLOR_CONVERT_VIDEO_CAPS`.
  - Public calls: `new`, `transform_caps`, `fixate_caps`, `set_caps`, `decide_allocation`, `perform`, shader helper string accessors.
- **Dependencies**
  - `gst/video/video.h`, GL forward declarations.
- **Integration role**
  - Contract used by GL elements and external users for conversion and negotiation.
- **Risks**
  - Macro-defined format list must stay aligned with `.c` implementation support paths.
- **Study notes**
  - `GST_GL_COLOR_CONVERT_VIDEO_CAPS` is key for pipeline compatibility debugging.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglconfig.h.meson`
- **Purpose**: Meson-generated compile-time feature matrix for GL subsystem.
- **Important symbols/config**
  - API toggles: `GST_GL_HAVE_OPENGL`, `..._GLES2`, `..._GLES3`.
  - Platform/window toggles: GLX/EGL/WGL/CGL/EAGL and window systems.
  - Optional capabilities: DMABUF, type availability macros.
- **Dependencies**
  - Meson configuration pipeline.
- **Integration role**
  - Controls conditional compilation across context creation, platform backends, and feature code paths.
- **Risks**
  - Misconfigured build flags can silently remove backend/API support.
- **Study notes**
  - When behavior differs across builds, inspect generated `gstglconfig.h` first.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglcontext.c`
- **Purpose**: Main `GstGLContext` implementation: context creation, activation, GL-thread model, proc loading, capability discovery.
- **Important symbols/config**
  - Constructors: `gst_gl_context_new()`, `gst_gl_context_new_wrapped()`.
  - Lifecycle: `gst_gl_context_create()`, `gst_gl_context_create_thread()`, finalize.
  - Thread dispatch: `gst_gl_context_thread_add()`.
  - Introspection: `gst_gl_context_fill_info()`, `gst_gl_context_check_gl_version()`, `gst_gl_context_check_feature()`.
  - Env-driven behavior: `GST_GL_PLATFORM`, `GST_GL_API`, `GST_GL_CONFIG`.
  - Sharing model: internal `ContextShareGroup`, `gst_gl_context_can_share()`, `gst_gl_context_is_shared()`.
- **Dependencies**
  - Backend-specific context files (GLX/EGL/CGL/WGL/EAGL), `GModule`, GL function loader, GL window/display abstractions.
- **Integration role**
  - Foundation of all GL operations in gst-plugins-base; owns execution thread and function table used everywhere else (including color convert).
- **Risks**
  - Complex threading/condition signaling around create/destroy.
  - Wrapped contexts rely on caller correctness (lifetime/current-thread assumptions).
  - API mismatch failures can be environment-dependent and hard to reproduce.
- **Study notes**
  - For debugging init failures, trace: display API → user API filter → choose_format → create_context → activate → fill_info.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglcontext.h`
- **Purpose**: Public `GstGLContext` API and class virtual interface.
- **Important symbols/config**
  - `GstGLContextError` enum and `GST_GL_CONTEXT_ERROR` domain.
  - Class vfuncs for backend implementations (`create_context`, `activate`, `get_proc_address`, config getters/setters).
  - Thread function typedef `GstGLContextThreadFunc`.
  - Public methods for lifecycle, querying, sharing, config, threading.
- **Dependencies**
  - GL forward declarations, GObject type system.
- **Integration role**
  - Defines extension points for platform backends and stable API for all GL users.
- **Risks**
  - Misuse of thread-affinity functions can produce undefined GL behavior.
- **Study notes**
  - Distinguish public stable calls vs backend vfunc responsibilities when extending platforms.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglcontext_private.h`
- **Purpose**: Internal context-private declarations/macros.
- **Important symbols/config**
  - Internal debug hooks: `gst_gl_context_debug`, `_gst_gl_context_debug_is_enabled()`.
  - Quirk application hook: `gst_gl_context_apply_quirks()`.
  - Wrapped-context internal type and config-data key (`GST_GL_CONTEXT_WRAPPED_GL_CONFIG_NAME`).
- **Dependencies**
  - Internal-only inclusion contract.
- **Integration role**
  - Connects context core with private debugging and quirk modules.
- **Risks**
  - Private ABI; should not leak into external consumers.
- **Study notes**
  - Useful map for where wrapped-context and quirk logic is wired into core flow.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglcontextconfig.c`
- **Purpose**: Implements well-known GL context config field names and enum-to-string helpers.
- **Important symbols/config**
  - Exported attribute-name constants (e.g., `"red-size"`, `"platform"`, `"samples"`).
  - Helpers: `gst_gl_config_caveat_to_string()`, `gst_gl_config_surface_type_to_string()`.
- **Dependencies**
  - `gstglcontextconfig.h` enum types/GTypes.
- **Integration role**
  - Normalizes config structure schema used by `GST_GL_CONFIG` and context config APIs.
- **Risks**
  - Schema drift if backend config producers/consumers diverge from these keys.
- **Study notes**
  - This file is schema/metadata, not selection logic.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglcontextconfig.h`
- **Purpose**: Public definitions for `GstGLContext` config structure schema.
- **Important symbols/config**
  - Canonical structure name: `GST_GL_CONFIG_STRUCTURE_NAME`.
  - Attribute indirection macros: `GST_GL_CONFIG_ATTRIB_NAME/GTYPE`.
  - Exported names + expected GTypes per config field.
  - Enums: `GstGLConfigCaveat`, `GstGLConfigSurfaceType`.
- **Dependencies**
  - Used by applications/backends building or parsing config structures.
- **Integration role**
  - Shared contract for portable config serialization/deserialization.
- **Risks**
  - Incorrect field type usage breaks request/get-config interoperability.
- **Study notes**
  - `GST_GL_CONFIG_STRUCTURE_SET_ARGS` helps keep typed `gst_structure_set()` calls consistent.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglcontextquirks.c`
- **Purpose**: Applies GPU/driver-specific runtime workarounds by patching function table entries.
- **Important symbols/config**
  - `gst_gl_context_apply_quirks()`.
  - Current quirks:
    - Disable VAO functions on PowerVR SGX 544MP.
    - Disable timer query functions on Mali-G52 when default FBO incomplete.
- **Dependencies**
  - `GstGLContext` vtable, vendor/renderer strings, framebuffer status calls.
- **Integration role**
  - Called from `gst_gl_context_fill_info()` to reduce known driver breakage.
- **Risks**
  - String-based vendor/renderer matching is brittle; may miss variants.
  - Disabling features can affect performance instrumentation/paths.
- **Study notes**
  - Central place to add targeted runtime mitigations without scattering checks.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstgldebug.c`
- **Purpose**: GL debug integration and async debug message utilities.
- **Important symbols/config**
  - GL debug callback setup: `_gst_gl_debug_enable()`, `_gst_gl_debug_callback`.
  - Marker insertion: `gst_gl_insert_debug_marker()`.
  - Async message buffer API: `gst_gl_async_debug_*`.
  - Category thresholds control behavior (`gldebug`, `gldebugmarker`, `GST_PERFORMANCE`).
- **Dependencies**
  - `GstGLContext` function table (`DebugMessageCallback`, marker extensions), GStreamer debug system.
- **Integration role**
  - Bridges OpenGL debug stream into GStreamer logging, and supports deferred log emission patterns.
- **Risks**
  - Debug overhead if categories enabled broadly.
  - Behavior is compile-time gated by `GST_DISABLE_GST_DEBUG`.
- **Study notes**
  - Marker output requires category threshold (`gldebugmarker` >= FIXME).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstgldebug.h`
- **Purpose**: Public API/macros for GL debug marker and async debug storage/output.
- **Important symbols/config**
  - `GstGLAsyncDebug` struct and lifecycle methods.
  - Logging helper macros: `GST_GL_ASYNC_CAT_LEVEL_LOG*`.
  - Conditional no-op macros when debug disabled.
- **Dependencies**
  - GStreamer debug categories/levels and GL context type.
- **Integration role**
  - Consumer-facing interface for consistent GL-related deferred logging.
- **Risks**
  - Callers must pair init/unset/free correctly to avoid leaks or stale refs.
- **Study notes**
  - Header cleanly abstracts debug-enabled vs debug-disabled builds.

