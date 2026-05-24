# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglfilterreflectedscreen.h

Source group: `group-024722-e84a8eda0943`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstgldownloadelement.c`
- **Purpose:** Implements `gldownload` (`GstGLDownloadElement`), the GL-to-non-GL boundary element. It negotiates and performs output as GL passthrough, system-memory download, DMABuf export, or NVMM (NVIDIA) handoff.
- **Important symbols/config:** `GstGlDownloadMode`; `gst_gl_download_element_transform_caps`, `set_caps`, `prepare_output_buffer`, `decide_allocation`, `propose_allocation`; compile-time branches for `GST_GL_HAVE_PLATFORM_EGL`, `GST_GL_HAVE_DMABUF`, `HAVE_NVMM`; caps features `memory:GLMemory`, `memory:DMABuf`, `memory:NVMM`.
- **Dependencies:** Core GStreamer (`GstBaseTransform`, caps/allocation/meta), GStreamer GL (`GstGLMemory`, sync meta, EGL image helpers), DMABuf allocator APIs, NVIDIA NvBuffer/NvEGL interop APIs.
- **Integration role:** Central adapter in GL pipelines (e.g., `glupload ! ... ! gldownload`) and used by bins (e.g., `glfilterbin`) to return data to downstream consumers in negotiated memory domain.
- **Risks:** Complex lifetime handling (custom NVMM allocator + custom `GstMeta` + overridden buffer dispose) can hide ref-cycle or release-order bugs; NVMM path is RGBA-restricted; DMABuf export fallback mutates negotiation mid-stream; platform-conditional code paths can diverge in quality/testing.
- **Study notes:** Focus on memory ownership edges (`gst_buffer_nvmm_dispose`, parent meta handoff), caps feature transforms (`_convert_dma_drm`), and fallback logic when DMABuf export fails.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstgldownloadelement.h`
- **Purpose:** Public type/state definition for `GstGLDownloadElement`.
- **Important symbols/config:** `GstGlDownloadMode` enum; instance fields `try_dmabuf_exports`, `dmabuf_allocator`, `foreign_dmabuf_pool/caps`, `add_videometa`.
- **Dependencies:** `GstGLBaseFilter` inheritance, `GstAllocator`, `GstBufferPool`, `GstCaps`.
- **Integration role:** Encodes runtime negotiation/output state used by `.c` in allocation and per-buffer processing.
- **Risks:** Type macro typo risk: `GST_GL_DOWNLOAD_ELEMENT_CLASS` casts with `GST_TYPE_GL_DISPLAY` instead of element class type.
- **Study notes:** Header is minimal but critical for mode/state machine understanding.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstgleffects.c`
- **Purpose:** Implements `gleffects`: a shader-based multi-effect GL filter and per-effect element registration (`gleffects_*` variants).
- **Important symbols/config:** Effect enum (`GST_GL_EFFECT_*`), `gst_gl_effects_set_effect`, shader cache (`shaderstable`), resource lifecycle (`gl_start/gl_stop`, `start/stop`), properties (`effect`, `hswap`, conditional `invert`), dynamic filter descriptor registration.
- **Dependencies:** GStreamer GL filter base, shader/stage APIs, hash table management, effect implementations declared in header/other source files.
- **Integration role:** User-facing visual effects element family; also exposes reusable shader lookup helper for effect implementations.
- **Risks:** Large switch for effect mapping is manual and brittle; runtime property support matrix is partially hardcoded; OpenGL matrix-state path for `hswap` is legacy-style and API-specific.
- **Study notes:** Trace three layers: generic `gleffects` class, per-effect descriptor subclasses, and effect function dispatch.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstgleffects.h`
- **Purpose:** Declares `GstGLEffects` types, effect descriptors, shared state, and effect function prototypes.
- **Important symbols/config:** `GstGLEffectsFilterDescriptor`, `NEEDED_TEXTURES`, curve IDs (`GST_GL_EFFECTS_CURVE_*`), GL API capability macros (`USING_OPENGL*`, `USING_GLES*`).
- **Dependencies:** `gstglfilter.h`, GL funcs, effect shader source include.
- **Integration role:** Shared contract for `gstgleffects.c` and effect implementation files.
- **Risks:** Class-wide mutable state (`shaderstable`, `midtexture[]`, `curve[]`) must stay synchronized with lifecycle hooks.
- **Study notes:** Use this as map of effect pipeline resources before reading individual effect implementations.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglelement.c`
- **Purpose:** One-time GL plugin subsystem init helper (`gl_element_init`).
- **Important symbols/config:** `g_once_init_enter/leave`; conditional platform init (`bcm_host_init`, `XInitThreads` via env vars).
- **Dependencies:** Platform windowing flags/macros and X11/Dispmanx APIs.
- **Integration role:** Called by many GL elements during registration (`GST_ELEMENT_REGISTER_DEFINE_WITH_CODE(... gl_element_init(plugin))`).
- **Risks:** Early-threading behavior on X11 depends on env configuration; platform init side-effects are global.
- **Study notes:** Small but central for cross-platform startup behavior.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglelements.h`
- **Purpose:** Shared declarations for GL element registration and `gl_element_init`.
- **Important symbols/config:** `GST_ELEMENT_REGISTER_DECLARE(...)` list for all GL elements.
- **Dependencies:** Core GStreamer plugin registration macros.
- **Integration role:** Aggregates registration symbols used by plugin init code.
- **Risks:** Missing/extra declarations can desync compile/link/plugin registration.
- **Study notes:** Treat as module index of GL element surface area.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglfilterapp.c`
- **Purpose:** Implements `glfilterapp`, allowing app-driven drawing via `client-draw` signal.
- **Important symbols/config:** Signal `client-draw(texture_id,width,height)->bool`; default shader creation in `gl_start`; fallback render when callback reports not drawn.
- **Dependencies:** GStreamer GL filter/FBO rendering helpers, GL shader utility.
- **Integration role:** Hook point for embedding custom GL rendering logic in pipeline without writing a full custom element.
- **Risks:** Signal callback executes in GL rendering path; misbehaving handlers can stall frame processing.
- **Study notes:** Core behavior is “try app draw, else default blit”.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglfilterapp.h`
- **Purpose:** Type declaration for `GstGLFilterApp`.
- **Important symbols/config:** Simple subclass of `GstGLFilter` without extra instance fields.
- **Dependencies:** `gstglfilter.h`.
- **Integration role:** ABI/type identity for the app-callback element.
- **Risks:** None beyond standard type macro correctness.
- **Study notes:** Implementation complexity is in `.c`, not struct layout.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglfilterbin.c`
- **Purpose:** Implements `glfilterbin`, a wrapper bin that standardizes `upload -> in_convert -> filter -> out_convert -> download`.
- **Important symbols/config:** Property `filter`; signal `create-element`; lazy filter creation during `NULL->READY`; ghost pads from upload sink/download src.
- **Dependencies:** `glupload`, `glcolorconvert`, `gldownload`, generic `GstBin`/state-change APIs.
- **Integration role:** Infrastructure element for dropping arbitrary GL filter chains into normal video pipelines with automatic upload/download.
- **Risks:** Dynamic replacement/removal of filter element during runtime needs strict state handling; link failures produce partial bin wiring.
- **Study notes:** Understand lifecycle around `gst_gl_filter_bin_set_filter` and `change_state` lazy creation.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglfilterbin.h`
- **Purpose:** Declares `GstGLFilterBin` structure and helper init APIs.
- **Important symbols/config:** Embedded element pointers (`upload`, `in_convert`, `filter`, `out_convert`, `download`) and class callback `create_element`.
- **Dependencies:** Core GStreamer bin/base/video and GL headers.
- **Integration role:** Public API for subclassers/integration code to provide a filter element.
- **Risks:** Exposed internal members imply tighter ABI coupling.
- **Study notes:** Read with `.c` to see which fields are ownership-bearing vs wiring references.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglfiltercube.c`
- **Purpose:** Implements `glfiltercube`, mapping input video texture onto rotating 3D cube faces.
- **Important symbols/config:** User properties (`red/green/blue`, `fovy/aspect/znear/zfar`), embedded vertex/fragment shaders, VBO/VAO setup, per-frame rotation updates.
- **Dependencies:** GL shader compilation helpers, FBO draw callback path, GL buffer/attribute APIs.
- **Integration role:** Demonstration/visual effect element using modern-ish programmable pipeline with explicit geometry.
- **Risks:** Projection params are exposed but actual shader uses fixed matrix uniform path not full camera math from properties; VAO usage is optional and path-dependent.
- **Study notes:** Rendering work is in `_callback`; texture-to-cube mapping is static arrays + indexed draw.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglfiltercube.h`
- **Purpose:** Type/state declaration for cube filter.
- **Important symbols/config:** Shader handle, geometry buffers (`vao`, `vertex_buffer`, `vbo_indices`), rotation state (`xrot/yrot/zrot`), visual/projection properties.
- **Dependencies:** `gstglfilter.h`, GL funcs/types.
- **Integration role:** Holds render resources across frames and lifecycle hooks.
- **Risks:** GL resource fields must be reset consistently in `gl_stop`.
- **Study notes:** Structure fields map directly to callback rendering steps.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglfilterglass.c`
- **Purpose:** Implements `glfilterglass`, a stylized reflection/glass scene effect with background gradient + transformed video planes.
- **Important symbols/config:** Two shaders (main glass shader + passthrough), timestamp/start-time-based rotation timing, draw helpers for gradient and textured quads with alpha.
- **Dependencies:** OpenGL fixed-function client-state APIs plus GLSL shader APIs, math/time functions.
- **Integration role:** Legacy GL-only visual effect element for reflective panel look.
- **Risks:** OpenGL-only (`supported_gl_api = GST_GL_API_OPENGL`) and heavy fixed-function usage limits portability; timing logic uses real-time deltas and frame assumptions (25fps heuristic).
- **Study notes:** Key flow: `filter_texture -> framebuffer callback -> background -> reflected plane -> main plane`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglfilterglass.h`
- **Purpose:** Type/state declaration for glass filter.
- **Important symbols/config:** `passthrough_shader`, `shader`, `timestamp`, `start_time`, in/out texture refs.
- **Dependencies:** `gstglfilter.h`.
- **Integration role:** Persists shader/timing state for animation across frames.
- **Risks:** Timing fields are simple and can drift with irregular timestamps.
- **Study notes:** Small header; behavior details all in `.c`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglfilterreflectedscreen.c`
- **Purpose:** Implements reflected-screen 3D effect with floor reflection/stencil blending modes.
- **Important symbols/config:** Properties for mode toggles (`active-graphic-mode`, `separated-screen`, `show-floor`) and projection params; scene draw helpers for screen/floor/background; GLU usage (`gluLookAt`, `gluDisk`).
- **Dependencies:** Legacy OpenGL immediate mode, GLU, stencil/depth/blend/fixed lighting state.
- **Integration role:** Another legacy demo-style visual filter in GL plugin set.
- **Risks:** Uses legacy APIs and global GL state mutations; OpenGL-only; code mixes compatibility-era callbacks (`gst_gl_context_use_fbo`) and may be fragile under modern/core contexts.
- **Study notes:** Understand two branches: separated-screen path vs show-floor reflection path with stencil operations.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglfilterreflectedscreen.h`
- **Purpose:** Type/state declaration for reflected-screen filter.
- **Important symbols/config:** Projection fields (`fovy/aspect/znear/zfar`) and mode toggles.
- **Dependencies:** `gstglfilter.h`.
- **Integration role:** Stores runtime configuration consumed during scene callback.
- **Risks:** None beyond legacy implementation constraints in `.c`.
- **Study notes:** Straightforward mapping of public properties to render behavior flags.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglfiltershader.c`
- **Purpose:** Implements `glshader`, a programmable shader filter with runtime shader sources/objects/uniform updates and optional app-provided shader signal.
- **Important symbols/config:** Properties `shader`, `vertex`, `fragment`, `uniforms`, `update-shader`; signal `create-shader`; `_maybe_recompile_shader` compilation/link path; `_set_uniform` typed uniform setter (int/float and optional graphene vec/matrix).
- **Dependencies:** GStreamer GL shader/stage APIs, optional Graphene boxed types, base filter rendering utilities.
- **Integration role:** General-purpose customizable shader node for GL pipelines; often used for rapid prototyping and app-controlled effects.
- **Risks:** Shader recompilation and uniform updates are lock-sensitive; unsupported uniform value types are silently FIXME-logged; runtime compile/link errors surface as element errors.
- **Study notes:** Critical logic is split into frame-time path (`filter` sets `time`) and render callback (`hcallback` uses current/recompiled shader).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglfiltershader.h`
- **Purpose:** Type/state definition for `GstGLFilterShader`.
- **Important symbols/config:** Persistent shader/source strings/uniform structure; flags `new_source`, `new_uniforms`, `update_shader`; frame `time`.
- **Dependencies:** `gstglfilter.h`.
- **Integration role:** Backing state for dynamic shader lifecycle and per-frame parameterization.
- **Risks:** Concurrent property changes vs render thread require correct lock discipline (implemented in `.c`).
- **Study notes:** Header gives exact mutable state machine inputs used by `_maybe_recompile_shader`.

