# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstgloverlaycompositor.c

Source group: `group-024748-12533fa40057`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglmixer.c`
- **Purpose:** Implements `GstGLMixer` (abstract `GstGLBaseMixer` subclass) and `GstGLMixerPad` for RGBA GL-texture video mixing via `GstVideoAggregator`.
- **Important symbols/config:** `gst_gl_mixer_aggregate_frames`, `gst_gl_mixer_process_textures`, `gst_gl_mixer_decide_allocation`, `_find_best_format` (forces RGBA), `_mixer_create_fbo`; pad templates require `GST_CAPS_FEATURE_MEMORY_GL_MEMORY` + `"RGBA"`.
- **Dependencies:** `GstAggregator`/`GstVideoAggregator`, GL context/thread helpers, `GstGLFramebuffer`, `GstGLBufferPool`, `GstGLSyncMeta`, GL-capable `gst_video_frame_map`.
- **Integration role:** Core base implementation for GL mixer plugins; subclasses provide `process_buffers` or `process_textures` virtuals; handles caps/allocation/query plumbing and FBO lifecycle.
- **Risks:** GL resource synchronization is mutex/cond-based; incorrect subclass behavior can race FBO readiness. Caps are tightly constrained to RGBA GL memory. Failures in context availability/allocation return flow errors or NEED_DATA.
- **Study notes:** Follow control path: `decide_allocation` -> FBO creation on GL thread -> `aggregate_frames` -> subclass processing -> sync meta marking.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglmixer.h`
- **Purpose:** Public API/type definitions for `GstGLMixer` and `GstGLMixerPad`.
- **Important symbols/config:** `GstGLMixerClass::process_buffers`, `::process_textures`; `GstGLMixerPad.current_texture`; helper APIs `gst_gl_mixer_class_add_rgba_pad_templates`, `gst_gl_mixer_process_textures`, `gst_gl_mixer_get_framebuffer`.
- **Dependencies:** `gstglbasemixer.h`, GL/video core types.
- **Integration role:** Contract for custom GL mixer elements: subclass this and implement one processing virtual.
- **Risks:** `process_textures` is skipped if `process_buffers` is implemented; users must honor that precedence.
- **Study notes:** Treat this header as the extension surface; `.c` handles negotiation/sync internals.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstgloverlaycompositor.c`
- **Purpose:** Implements overlay compositing helper that uploads `GstVideoOverlayCompositionMeta` rectangles into GL textures and draws them.
- **Important symbols/config:** Internal `GstGLCompositionOverlay`; shader source `fragment_shader`; `yinvert` property; APIs `gst_gl_overlay_compositor_upload_overlays`, `draw_overlays`, `add_caps`.
- **Dependencies:** `GstGLShader`, GL buffer/VAO APIs, overlay meta (`GstVideoOverlayRectangle`, composition meta), `GstGLSyncMeta`.
- **Integration role:** Reusable utility for GL sinks/filters to render subtitle/UI overlays on video textures.
- **Risks:** Per-overlay upload/vertex-buffer rebuild can be expensive; alpha correctness depends on `BlendFuncSeparate` availability; rectangle cache matching is pointer-based.
- **Study notes:** Understand lifecycle: parse metas -> reuse/create overlay objects -> upload ARGB to GL memory -> draw with blending.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstgloverlaycompositor.h`
- **Purpose:** Public opaque API for `GstGLOverlayCompositor`.
- **Important symbols/config:** constructor, overlay upload/draw/free methods, `gst_gl_overlay_compositor_add_caps`.
- **Dependencies:** GL forward declarations + video types.
- **Integration role:** Header-level helper for elements that must advertise/consume overlay-composition metadata and render it in GL.
- **Risks:** Struct is not strictly opaque in C layout, but should still be treated as internal/private by users.
- **Study notes:** Pair `add_caps` during caps setup with `upload_overlays` + `draw_overlays` at render time.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglpixelformat.c`
- **Purpose:** Stub translation unit (only config include).
- **Important symbols/config:** None in this file.
- **Dependencies:** Build-time `config.h`.
- **Integration role:** Likely placeholder for pixel-format-related compilation unit organization.
- **Risks:** No runtime logic; risk is only confusion during code navigation.
- **Study notes:** Look for actual pixel-format logic in other GL files/headers.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglquery.c`
- **Purpose:** Implements `GstGLQuery` abstraction over OpenGL query objects (time elapsed/timestamp).
- **Important symbols/config:** `gst_gl_query_init/unset/new/free`, `start/end/counter/result`; mappings `_gst_gl_query_type_to_gl`; debug logging hooks via `GstGLAsyncDebug`.
- **Dependencies:** `GstGLContext` vtable query functions (`GenQueries`, `BeginQuery`, `QueryCounter`, `GetQueryObject*`).
- **Integration role:** Timing/perf instrumentation for GL operations in GStreamer GL components.
- **Risks:** API assumes correct call pairing (`start`/`end`), and results are undefined if query unsupported; `g_return_if_fail` guards are debug-time assertions.
- **Study notes:** Unsupported contexts are handled gracefully (`supported = FALSE`, operations become no-ops returning 0).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglquery.h`
- **Purpose:** Declares `GstGLQueryType`, `GstGLQuery` struct, lifecycle/operation APIs, and logging convenience macros.
- **Important symbols/config:** `GST_GL_QUERY_TIME_ELAPSED`, `GST_GL_QUERY_TIMESTAMP`; macro wrappers `gst_gl_query_start_log*`, `gst_gl_query_counter_log*`.
- **Dependencies:** GL forward types + `gstgldebug.h`.
- **Integration role:** Public API enabling components to add measurable GL query points with optional async log context.
- **Risks:** Struct exposed but treated as opaque-ish stateful object; misuse can break sequencing invariants.
- **Study notes:** Macro helpers freeze/thaw debug state around query start/counter.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglrenderbuffer.c`
- **Purpose:** Implements GL renderbuffer memory allocator (`GstGLRenderbufferAllocator`) as `GstGLBaseMemory` subclass.
- **Important symbols/config:** `_gl_rbo_create/destroy`, `gst_gl_renderbuffer_init_once`, allocation params constructors, accessors for width/height/format/id.
- **Dependencies:** GL context funcs (`GenRenderbuffers`, `RenderbufferStorage`), base memory allocator framework, GL format utilities.
- **Integration role:** Provides renderbuffer-backed GPU memory objects for pipelines needing render targets/depth-like storage.
- **Risks:** Renderbuffers are intentionally non-mappable/non-copyable; wrong expectations in callers will fail. Wrapped-handle ownership must be respected to avoid double delete.
- **Study notes:** Allocation params carry wrap-vs-alloc flags; allocator registration name is `"GLRenderbuffer"`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglrenderbuffer.h`
- **Purpose:** Public type/allocator/params declarations for GL renderbuffer memory.
- **Important symbols/config:** `GST_GL_RENDERBUFFER_ALLOCATOR_NAME`, `GstGLRenderbuffer`, `GstGLRenderbufferAllocationParams`, constructors, `gst_is_gl_renderbuffer`, accessors.
- **Dependencies:** `gstglbasememory.h`.
- **Integration role:** API boundary for allocating or wrapping GL renderbuffer handles in GStreamer memory model.
- **Risks:** Deprecated `GST_TYPE_GL_RENDERBUFFER` noted as having no use since 1.22.
- **Study notes:** Use params constructors instead of direct allocator `alloc`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglshader.c`
- **Purpose:** Implements `GstGLShader` program object: stage attach/detach, link, use, uniform/attribute APIs, lifecycle cleanup.
- **Important symbols/config:** `gst_gl_shader_new*`, `attach/detach`, `link/release`, `set_uniform_*`, `get_attribute_location`, `bind_*_location`; private uniform-location cache hash table.
- **Dependencies:** `GstGLSLStage`, `GstGLSLFuncs` compatibility vtable (`gl` vs ARB paths), GL context thread cleanup.
- **Integration role:** Central program-management layer used by compositor/mixers and other GL elements.
- **Risks:** Many methods require GL-thread context and linked program; runtime checks guard but misuse can still produce invalid GL state. Link errors surface via `GError`.
- **Study notes:** `_gst_glsl_funcs_fill` abstracts modern vs legacy shader APIs; uniform lookup is cached by name.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglshader.h`
- **Purpose:** Public API for `GstGLShader`.
- **Important symbols/config:** constructors, attach/link/release/use functions, full uniform setter family, attribute/frag-data binding.
- **Dependencies:** GL forward types and `GstGLSLStage`.
- **Integration role:** Main consumer-facing interface for shader program operations in gst-gl.
- **Risks:** API assumes caller handles proper context/threading and program state.
- **Study notes:** Function families map directly to `glUniform*`/matrix calls.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglshaderstrings.c`
- **Purpose:** Provides reusable GLSL string constants and helpers for default fragment strings with context-appropriate precision.
- **Important symbols/config:** `gst_gl_shader_string_vertex_default`, transform vertex variants, precision snippets, `*_fragment_get_default`, external OES variant.
- **Dependencies:** GLSL capability checks via context precision helpers.
- **Integration role:** Shared shader-source building blocks used by stage/shader creators.
- **Risks:** Deprecated static fragment constants can drift from preferred dynamic helpers.
- **Study notes:** `gst_gl_shader_string_get_highest_precision` selects `highp` vs `mediump` only when precision qualifiers are supported.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglshaderstrings.h`
- **Purpose:** Declares shader string globals and helper constructors.
- **Important symbols/config:** precision strings, default vertex strings, deprecation markers for old fragment constants.
- **Dependencies:** GL/GStreamer base headers.
- **Integration role:** Header access point for reusable GLSL snippets.
- **Risks:** Mixing deprecated constants with new APIs may reduce portability/flexibility.
- **Study notes:** Prefer runtime string builders over deprecated fixed strings.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglsl.c`
- **Purpose:** GLSL utility layer: version/profile parsing/validation, GL->GLSL mapping, context capability checks, shader-source mangling utilities.
- **Important symbols/config:** `gst_glsl_version/profile_*`, `gst_gl_context_supports_glsl_profile_version`, `_gst_glsl_mangle_shader`, precision support checks.
- **Dependencies:** `GstGLContext` API/version/features, regex-based source transforms, private GLSL vtable fill.
- **Integration role:** Compatibility backbone enabling shader code adaptation across GL/GLES versions/profiles/texture targets.
- **Risks:** Regex-based mangling can be brittle for unusual shader code layouts; version/profile assumptions are strict and may reject borderline-valid shaders.
- **Study notes:** `_gst_glsl_mangle_shader` pipeline: extension fixup -> texture function rename -> sampler rename -> varying/attribute rewrite -> fragment output rewrite.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglsl.h`
- **Purpose:** Public GLSL utility API and enums.
- **Important symbols/config:** `GstGLSLError`, `GstGLSLVersion`, `GstGLSLProfile`; parse/format helpers; context capability predicates.
- **Dependencies:** GL forward types.
- **Integration role:** Shared API for all gst-gl shader tooling.
- **Risks:** Profile enum supports bitmasks; some APIs require single-profile semantics, so callers must avoid invalid combinations.
- **Study notes:** `GST_GLSL_PROFILE_ANY` is a broad sentinel; parsing APIs normalize strict version/profile rules.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglsl_private.h`
- **Purpose:** Internal declarations for GLSL helper vtable and non-public utility functions.
- **Important symbols/config:** `GstGLSLFuncs`, `_gst_glsl_funcs_fill`, `_gst_glsl_shader_string_find_version`, `_gst_glsl_mangle_shader`.
- **Dependencies:** GL function table types.
- **Integration role:** Internal bridge used by shader/stage implementations for cross-API function dispatch.
- **Risks:** Private API; external use would be unstable.
- **Study notes:** Keep in sync with implementation vtable fields and GL fallback paths.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglslstage.c`
- **Purpose:** Implements `GstGLSLStage` (single shader stage object): source management, compilation, version/profile handling.
- **Important symbols/config:** constructors `new_with_string(s)`, defaults, `set_strings`, `compile`, getters; `_maybe_prepend_version` for ES-on-GL3 workaround.
- **Dependencies:** GLSL utilities, GL context thread execution, shader string helpers.
- **Integration role:** Stage-level unit consumed by `GstGLShader` program linking.
- **Risks:** Compilation done via GL thread callback; error propagation depends on `GError`. `stage->priv->compiled` is set after compile call path and relies on result handling correctness.
- **Study notes:** Compilation logs are surfaced; unsupported version/profile combinations are rejected early in `set_strings`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglslstage.h`
- **Purpose:** Public API for `GstGLSLStage`.
- **Important symbols/config:** constructors, default vertex/fragment stage creators, compile, getters, `set_strings`.
- **Dependencies:** `gstglsl.h`.
- **Integration role:** Stage abstraction for building/linking shader programs in gst-gl.
- **Risks:** Callers must provide sources/profiles compatible with target context.
- **Study notes:** Designed to be combined into `GstGLShader`; stage handle is valid only post-compile.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglsyncmeta.c`
- **Purpose:** Implements `GstGLSyncMeta` buffer metadata for GL synchronization points and waits (GPU/GPU, CPU/GPU).
- **Important symbols/config:** `gst_buffer_add_gl_sync_meta(_full)`, `gst_gl_sync_meta_set_sync_point`, `wait`, `wait_cpu`; default callbacks use `FenceSync/WaitSync/ClientWaitSync`.
- **Dependencies:** `GstBuffer` meta framework, GL sync functions, context-thread execution helper.
- **Integration role:** Cross-element synchronization primitive ensuring correct ordering when GL buffers move across contexts/pipeline stages.
- **Risks:** If sync objects/functions unavailable, fallback (`Finish`) can stall heavily. Meta copy semantics depend on full-buffer copy path.
- **Study notes:** Transform handler duplicates callback table and re-establishes sync state during buffer meta copy.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglsyncmeta.h`
- **Purpose:** Public declaration of `GstGLSyncMeta` and related APIs/constants.
- **Important symbols/config:** `GST_BUFFER_POOL_OPTION_GL_SYNC_META`, meta struct callback fields, add/set/wait APIs.
- **Dependencies:** GL forward types, `GstMeta`/`GstBuffer`.
- **Integration role:** Enables buffer pools/elements to opt into GL sync metadata for safe interop.
- **Risks:** Exposed callback function pointers permit custom behavior; incorrect implementations can break synchronization guarantees.
- **Study notes:** Use `gst_buffer_get_gl_sync_meta()` macro for retrieval and guard for NULL.

