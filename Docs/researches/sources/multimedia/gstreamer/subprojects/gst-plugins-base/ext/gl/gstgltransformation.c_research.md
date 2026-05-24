# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstgltransformation.c

Source group: `group-024724-746c7fb4224d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglstereosplit.c`
- **Purpose:** Implements `glstereosplit`, a GL-memory-only element that converts one stereoscopic stream into two output pads (`left`, `right`) using `GstGLViewConvert`.
- **Important symbols/config:** `SUPPORTED_GL_APIS`; pad templates (`sink`, `left`, `right`) constrained to `video/x-raw(memory:GLMemory), format=RGBA`; context lifecycle helpers (`ensure_context*`, `_find_local_gl_context_unlocked`); caps logic (`stereosplit_set_output_caps`, `strip_mview_fields`).
- **Dependencies:** GStreamer core/pad/query/event APIs, `gst/gl` context/display negotiation, `GstGLViewConvert`, multiview caps fields/flags.
- **Integration role:** Negotiates multiview capabilities with both downstream branches, sets converter caps (`multiview-mode=separated, views=2`), splits converted buffer planes into left/right output buffers, and answers context/allocation/caps queries.
- **Risks:** Concurrency-sensitive context lock dropping/reacquire paths are complex; allocation logic is minimal; potential typo/bug in chain path where `GST_BUFFER_FLAG_UNSET` for right buffer is applied to `left` again.
- **Study notes:** Good reference for GL context negotiation in multi-pad elements and for multiview caps intersection strategy across two downstream peers.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglstereosplit.h`
- **Purpose:** Declares `GstGLStereoSplit` type and instance layout.
- **Important symbols/config:** Holds three pads, GL display/context pointers, `GstGLViewConvert*`, and `GRecMutex context_lock`.
- **Dependencies:** `gst/gst.h`, `gst/video/video.h`, `gst/gl/gl.h`.
- **Integration role:** Private state contract consumed by `gstglstereosplit.c`.
- **Risks:** Public struct exposes internal fields to C users; lock discipline must match implementation.
- **Study notes:** Minimal header; behavior is defined almost entirely in the `.c`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstgltestsrc.c`
- **Purpose:** `gltestsrc` source element generating test patterns directly into GL textures/FBO.
- **Important symbols/config:** `pattern` enum/property (`smpte`, `snow`, `mandelbrot`, etc.), `is-live` property, fixed RGBA GL-memory src caps, `GstGLBaseSrc` hooks (`gl_start`, `gl_stop`, `fill_gl_memory`).
- **Dependencies:** `GstGLBaseSrc`, `GstGLFramebuffer`, pattern backend interface from `gltestsrc.h` (`SrcFuncs`).
- **Integration role:** Produces GPU-native test textures for GL pipelines without CPU upload.
- **Risks:** Pattern-switch path depends on backend `SrcFuncs` correctness; failures in init/fill return errors at runtime.
- **Study notes:** Good example of pattern-pluggable rendering via callback into FBO draw path.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstgltestsrc.h`
- **Purpose:** Type/struct declaration for `GstGLTestSrc`.
- **Important symbols/config:** Tracks requested vs active pattern, FBO, function table pointer, and opaque implementation pointer.
- **Dependencies:** `gst/gl/gl.h`, local `gltestsrc.h` pattern API.
- **Integration role:** Defines private state used by runtime pattern dispatch in `.c`.
- **Risks:** Lifetime of `src_impl` must stay aligned with `src_funcs`.
- **Study notes:** Clear separation between generic source element and per-pattern renderer.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstgltransformation.c`
- **Purpose:** `gltransformation` GL filter for translation/rotation/scale/pivot/projection with optional affine-meta passthrough optimization.
- **Important symbols/config:** Properties `fov`, `ortho`, `rotation-*`, `translation-*`, `scale-*`, `pivot-*`, read-only `mvp-matrix`; `gst_gl_transformation_build_mvp`; navigation coordinate remap helpers.
- **Dependencies:** `GstGLFilter/GstGLBaseFilter/GstBaseTransform`, Graphene matrices/vectors/rays/planes, shader helpers from `gstglutils`.
- **Integration role:** Builds MVP/inverse matrices, renders textured quad with shader, rewrites navigation event coordinates, can encode transform into `GstVideoAffineTransformationMeta` instead of re-rendering.
- **Risks:** Matrix math and coordinate mapping are nontrivial; passthrough decision depends on exact equality checks; GL resource lifecycle must match context lifetime.
- **Study notes:** Key file for understanding GL transform math and event-space remapping in GStreamer.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstgltransformation.h`
- **Purpose:** Declares `GstGLTransformation` state.
- **Important symbols/config:** GL shader/VAO/VBO ids, transform properties, projection params, Graphene matrix caches (including inverses), affine-meta support flag.
- **Dependencies:** `gstglfilter`, GL funcs, Graphene.
- **Integration role:** Storage backing property updates, rendering callback, and event transforms.
- **Risks:** Manual allocation/free of many Graphene objects requires strict finalize discipline.
- **Study notes:** Header mirrors the element’s dataflow: properties -> matrices -> shader uniforms.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstgluploadelement.c`
- **Purpose:** Implements `glupload` element: uploads non-GL frames into GL memory/textures.
- **Important symbols/config:** Wraps `GstGLUpload` helper; transform/alloc/fixate paths forward to upload helper APIs; prefer-passthrough enabled.
- **Dependencies:** `GstGLBaseFilter` + `GstBaseTransform`, `GstGLUpload` APIs, GL context discovery from base class.
- **Integration role:** Common ingress bridge from CPU/system memory into GL pipelines.
- **Risks:** Internal `upload` object is lazily created with lock handoff; reconfigure loop in `prepare_output_buffer` is subtle; `get_unit_size` currently returns `TRUE` regardless of parse success.
- **Study notes:** Central reference for negotiation/allocation integration with `GstGLUpload`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstgluploadelement.h`
- **Purpose:** Type declaration for `GstGLUploadElement`.
- **Important symbols/config:** Only private field is `GstGLUpload *upload`.
- **Dependencies:** `gst/video/video.h`, `gst/gl/gstgl_fwd.h`.
- **Integration role:** Minimal ABI for plugin type registration and instance casting.
- **Risks:** None beyond ownership of `upload`.
- **Study notes:** Thin wrapper header; most behavior delegated to helper object.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglutils.c`
- **Purpose:** Utility for GL-thread-safe shader compilation/link (`gst_gl_context_gen_shader`).
- **Important symbols/config:** `_compile_shader` worker struct/function; compiles optional vertex/fragment stages, attaches, links, returns `GstGLShader*`.
- **Dependencies:** `gst/gl` shader and GLSL stage APIs; GL context thread dispatch (`gst_gl_context_thread_add`).
- **Integration role:** Shared helper used by elements like `gltransformation` and `glvideomixer` to avoid duplicating shader setup.
- **Risks:** Error paths log and return with partial cleanup; relies on caller handling `NULL` shader result.
- **Study notes:** Good canonical pattern for “compile on GL thread, return handle synchronously”.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglutils.h`
- **Purpose:** Declares `gst_gl_context_gen_shader`.
- **Important symbols/config:** Single exported helper signature.
- **Dependencies:** `gst/gl/gl.h`.
- **Integration role:** Cross-file utility API boundary.
- **Risks:** None in header.
- **Study notes:** Very small, intentionally scoped helper interface.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglvideoflip.c`
- **Purpose:** `glvideoflip` bin element that implements orientation/flip by wiring `capsfilter -> gltransformation -> capsfilter`.
- **Important symbols/config:** `method`/`video-direction` properties, pad probes for caps/query/tag interception, orientation-to-transform mapping (`_set_active_method`).
- **Dependencies:** `GstBin`, `GstVideoDirection` interface, child elements (`capsfilter`, `gltransformation`), video-orientation tag parsing.
- **Integration role:** User-facing flip/orientation wrapper that delegates GPU math to `gltransformation` while managing caps swaps and PAR adjustments.
- **Risks:** Probe-driven negotiation is intricate; wrong lock/use order could desync active method vs caps; unsupported custom orientation is warning-only.
- **Study notes:** Useful pattern for building higher-level bin wrappers around reusable GL primitives.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglvideoflip.h`
- **Purpose:** Declares `GstGLVideoFlip` bin state.
- **Important symbols/config:** Ghost pads, child elements, probe ids, cached input caps, method/tag/active orientation fields, aspect ratio cache.
- **Dependencies:** `gst/gl/gl.h`, `gst/video/video.h`.
- **Integration role:** State contract for probe and property coordination in `.c`.
- **Risks:** Probe IDs and child element pointers must remain valid across lifecycle transitions.
- **Study notes:** Explains why element is a bin, not a direct filter.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglvideomixer.c`
- **Purpose:** Implements GL compositor/mixer (`glvideomixer` bin + core element), including per-pad geometry, crop, blending, sizing policy, metadata propagation, and navigation event routing.
- **Important symbols/config:** Multiple enums (`background`, blend equation/function, sizing policy); custom sink pad type `GstGLVideoMixerPad`; background shaders (checker + texture shader); per-pad properties (`xpos`, `ypos`, `width`, `height`, `alpha`, crop, blend params, align).
- **Dependencies:** `GstGLMixer`, `GstVideoAggregator`, `GstChildProxy`, `gstglutils` shader helper, GL vtable operations, affine/meta helpers.
- **Integration role:** Core multi-stream compositor in GL plugin family; `glvideomixer` bin exposes request pads/proxy controls while `glvideomixerelement` performs rendering.
- **Risks:** Large surface area with lock-sensitive iteration and GL resource management; blend configuration validation can skip pads; geometry/crop math and navigation remap are easy regression points.
- **Study notes:** This is a central, high-complexity file for understanding GL aggregation and per-pad control binding in GStreamer.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglvideomixer.h`
- **Purpose:** Public types/enums and struct for GL video mixer.
- **Important symbols/config:** Enumerations for background, blend equation/function, sizing policy; `GstGLVideoMixer` fields for shaders, buffers, output texture, geometry-change flag.
- **Dependencies:** `gst/gl/gstglmixer.h`.
- **Integration role:** Defines plugin API surface for mixer properties and pad behavior.
- **Risks:** Enum/API compatibility matters for external users and docs.
- **Study notes:** Complements the `.c` by exposing configurable behavior contract.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglviewconvert.c`
- **Purpose:** `glviewconvert` element wrapper around `GstGLViewConvert` for stereoscopic/multiview format conversion.
- **Important symbols/config:** Properties for input/output multiview overrides and downmix mode; set-caps forces RGBA + GL memory features; overrides `submit_input_buffer`/`generate_output`.
- **Dependencies:** `GstGLFilter`/`GstBaseTransform`, `GstGLViewConvert` library object.
- **Integration role:** Negotiation and runtime bridge between pipeline caps and reusable converter component.
- **Risks:** Caps rewriting to RGBA/GLMemory assumes compatible upstream/downstream GL flow; behavior depends heavily on underlying `GstGLViewConvert`.
- **Study notes:** Thin adapter layer; best studied together with lower-level `GstGLViewConvert` implementation.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglviewconvert.h`
- **Purpose:** Type declaration for `GstGLViewConvertElement`.
- **Important symbols/config:** Contains `GstGLFilter` base and `GstGLViewConvert *viewconvert`.
- **Dependencies:** `gst/gl/gstglfilter.h`.
- **Integration role:** Minimal state interface between plugin registration and converter wrapper implementation.
- **Risks:** None specific in header.
- **Study notes:** Confirms wrapper architecture (element delegates to helper object).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstopengl.c`
- **Purpose:** Plugin entry point registering all OpenGL elements in this module.
- **Important symbols/config:** `plugin_init` with conditional registration (`HAVE_GRAPHENE`, `HAVE_JPEG/HAVE_PNG`, `GST_GL_HAVE_OPENGL`, Cocoa windowing).
- **Dependencies:** Build-time config macros, `gstglelements.h`, specific element headers.
- **Integration role:** Central registry tying compiled element set to runtime plugin availability.
- **Risks:** Registration list must stay consistent with build options/sources; mismatches cause missing element surprises.
- **Study notes:** Quick map of the plugin’s feature surface and conditional components.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/meson.build`
- **Purpose:** Build manifest for `gstopengl` shared library, source/header docs list, and optional dependency gating.
- **Important symbols/config:** `opengl_sources`/`opengl_headers`; optional deps (`graphene-gobject-1.0`, `libpng`, `libjpeg`, Cocoa frameworks, X11, DRM/EGL, NVMM); conditional source inclusion (`gstgltransformation.c`, `gstglvideoflip.c`, etc.).
- **Dependencies:** Meson options (`gl`, `gl-graphene`, `gl-png`, `gl-jpeg`), detected platform GL/windowing libs, `gstgl_dep` and base GStreamer deps.
- **Integration role:** Determines which elements are built and which feature macros (`HAVE_GRAPHENE`, `HAVE_PNG`, `HAVE_JPEG`) feed both code compilation and runtime registration paths.
- **Risks:** Feature skew between build flags and runtime expectations; platform-specific branches (ObjC ARC, Cocoa frameworks, DRM headers) can break portability.
- **Study notes:** Critical for understanding why some GL elements exist or are absent in a given build artifact.

