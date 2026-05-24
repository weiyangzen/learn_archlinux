# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglutils_private.h

Source group: `group-024749-4ca2086dcc85`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglupload.c`

- **Purpose:** Implements `GstGLUpload`, a strategy-based uploader that converts/forwards incoming video buffers into GL-usable textures (`memory:GLMemory`) across many memory backends (GL memory, system memory, DMABuf, upload meta, vendor paths like VIV/NVMM).
- **Important symbols/configuration:**  
  `UploadMethod` vtable (`new/transform_caps/accept/propose_allocation/perform/free`), `upload_methods[]` priority order, `GstGLUploadPrivate` state (`in/out caps`, `video info`, selected method, reconfigure bookkeeping), `GST_GL_UPLOAD_MAX_PLANES`, texture-target handling helpers (`_caps_get_texture_target`, `_structure_check_target`, `_caps_intersect_texture_target`).
- **Dependencies:** Core GStreamer caps/query/video APIs, GL memory/buffer pool allocators, EGL image APIs, DMABuf allocators and DRM format conversion helpers, optional platform/vendor blocks under `GST_GL_HAVE_DMABUF`, `GST_GL_HAVE_PLATFORM_EGL`, `GST_GL_HAVE_VIV_DIRECTVIV`, `HAVE_NVMM`.
- **Integration role:** Central upload decision point used by GL elements; negotiates caps, proposes allocation pools/allocators, chooses the best uploader at runtime, and returns `GST_GL_UPLOAD_DONE/RECONFIGURE/ERROR`. It also preserves timestamps/flags on output buffers and falls back between methods dynamically.
- **Key behavior notes:**  
  Method selection is incremental with failover; reconfigure can be triggered when caps/texture-target/context constraints mismatch; direct DMABuf and external-OES paths are gated by EGL and extension support; raw upload is intentionally last fallback.
- **Risks:** Very high caps-negotiation complexity; subtle mismatch between negotiated caps and real buffer memory types can force renegotiation loops; strict plane/memory assumptions; platform-specific branches can diverge in behavior; EGL modifier support checks are critical to avoid invalid imports.
- **Study notes:** Start by tracing `gst_gl_upload_perform_with_buffer()` + `_upload_find_method()`, then inspect each method’s `accept()` contract and `transform_caps()` mapping. The `upload_methods[]` order effectively defines performance/zero-copy preference.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglupload.h`

- **Purpose:** Public API declaration for `GstGLUpload`.
- **Important symbols/configuration:** `GstGLUploadReturn` enum (including private-ish `GST_GL_UPLOAD_UNSHARED_GL_CONTEXT`), opaque `GstGLUpload` object/class, API functions for create/configure/transform/fixate/propose-allocation/perform.
- **Dependencies:** `gst/video/video.h`, GL forward declarations (`gstgl_fwd.h`), GObject type macros.
- **Integration role:** Contract used by GL-capable elements to perform upload negotiation and conversion without binding to backend-specific code paths.
- **Risks:** Return-code semantics require callers to correctly handle `RECONFIGURE` and context-sharing failures; misuse can produce negotiation deadlocks.
- **Study notes:** Pair this header with `gst_gl_upload_perform_with_buffer()` and `gst_gl_upload_fixate_caps()` in `.c` for lifecycle understanding.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglutils.c`

- **Purpose:** Misc GL utility layer: context discovery/propagation helpers, caps/texture-target helpers, plane-size math, affine matrix conversion, and DMABuf<->GST format translation utilities.
- **Important symbols/configuration:**  
  Context utilities (`gst_gl_ensure_element_data`, `gst_gl_handle_set_context`, `gst_gl_handle_context_query`, `gst_gl_query_local_gl_context`, internal `gst_gl_run_query`), texture-target value helpers, matrix helpers (`gst_gl_multiply_matrix4`, affine NDC conversion), DRM transform APIs with `GstGLDrmFormatFlags`.
- **Dependencies:** GStreamer element/query/context framework, GL display/context types, optional X11/Wayland display wrappers, EGL and DRM helpers under compile-time guards.
- **Integration role:** Shared infrastructure used by multiple GL components (including uploader/viewconvert) for negotiation correctness and platform interop.
- **Risks:** Context-type mismatch handling is delicate; wrong display/context propagation can break sharing; DRM format transforms depend on EGL and modifier support and can silently prune caps.
- **Study notes:** For debugging negotiation issues, follow `_gst_context_query()` flow and `gst_gl_dma_buf_transform_*()` filtering paths with flag combinations (`LINEAR_ONLY`, `DIRECT_IMPORT`, `INCLUDE_EMULATED`).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglutils.h`

- **Purpose:** Public declarations for GL utility APIs.
- **Important symbols/configuration:**  
  Context helper APIs, plane-size helpers, texture-target conversion APIs, affine transform APIs, `GstGLDrmFormatFlags`, DMABuf format transform APIs.
- **Dependencies:** Video core/meta headers, GL forward declarations.
- **Integration role:** Stable surface for GL elements to share context negotiation logic and format/geometry conversion utilities.
- **Risks:** Flag-driven DRM transform behavior can be misunderstood by callers if they treat APIs as pure mapping instead of capability-filtered mapping.
- **Study notes:** `GstGLDrmFormatFlags` is key to understanding why caps results differ across direct import vs shader/emulated paths.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglutils_private.h`

- **Purpose:** Internal-only declaration for `gst_gl_run_query`.
- **Important symbols/configuration:** `G_GNUC_INTERNAL gboolean gst_gl_run_query(...)`.
- **Dependencies:** GL forward declarations and GStreamer element/query types.
- **Integration role:** Enables private cross-file reuse of pad-query iteration logic without exposing it as public API.
- **Risks:** Minimal; mainly ABI visibility discipline.
- **Study notes:** Used by context query helpers to probe neighbors on src/sink pads.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglviewconvert.c`

- **Purpose:** Implements `GstGLViewConvert`, a shader-based multiview/stereo converter for GL RGBA textures (mono, side-by-side, top-bottom, interleaved, checkerboard, separated/frame-by-frame, downmix modes).
- **Important symbols/configuration:**  
  `GstGLViewConvertPrivate` runtime state, property overrides (`input/output mode/flags`, `downmix-mode`), caps template requiring `memory:GLMemory` RGBA + texture-targets, caps expansion/fixation pipeline (`_expand_structure`, `_fixate_texture_target`), shader generation (`_get_shader_string`), GL render path (`_do_view_convert_draw`), input/output queueing (`submit_input_buffer` / `get_output`).
- **Dependencies:** GL shader/framebuffer/memory APIs, multiview video metadata/types, affine transform meta handling, GL sync meta for cross-thread/resource synchronization.
- **Integration role:** Negotiates compatible multiview caps, then executes conversion in GL thread into output GL textures; supports passthrough when layout/flags/size/target already match.
- **Risks:** Complex caps expansion around multiview flags/PAR can be error-prone; frame-by-frame requires paired buffers and bundle flags; output to external-OES is intentionally restricted to passthrough; shader init/link and MRT support depend on GL profile/features.
- **Study notes:** Read in this order: `gst_gl_view_convert_set_caps()` -> `transform_caps/fixate_caps()` -> `_init_view_convert()` -> `_do_view_convert()` -> `get_output()`. Most behavioral surprises come from mode/flag overrides and texture-target fixation.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gstglviewconvert.h`

- **Purpose:** Public API/type declarations for multiview GL converter.
- **Important symbols/configuration:** `GstGLStereoDownmix` enum, `GstGLViewConvert` struct fields (context/shader/info/targets/state), API methods for caps negotiation, buffer submit/get, reset, context set, one-shot `perform`.
- **Dependencies:** GStreamer memory/video and GL forward declarations.
- **Integration role:** Exposes reusable conversion engine for GL elements handling stereo/multiview pipelines.
- **Risks:** Callers must respect object state machine (`set_context`, `set_caps`, then submit/get output) and frame-by-frame bundling semantics.
- **Study notes:** Header documents capability surface; behavioral constraints (RGBA-only conversion, target restrictions, override semantics) are enforced in `.c`.

