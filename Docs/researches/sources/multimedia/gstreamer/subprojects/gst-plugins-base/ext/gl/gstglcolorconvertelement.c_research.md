# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglcolorconvertelement.c

Source group: `group-024721-23e6caae05b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/caopengllayersink.h`
- **Purpose:** Declares a macOS-specific GL video sink (`GstCAOpenGLLayerSink`) that renders into a `CAOpenGLLayer`.
- **Important symbols/configuration:**  
  `GstCAOpenGLLayerSink` stores caps/video info, GL display/contexts, current/next texture buffers, CoreAnimation layer pointer, aspect-ratio flag, draw lock, and redisplay GL objects (`shader`, `vao`, `vbo`, attributes).  
  Exposes `gst_ca_opengl_layer_sink_get_type()` and bin type getter.
- **Dependencies:** GStreamer core/video, `gst-gl`, Cocoa bridge layer type (`gstglcaopengllayer.h`), OpenGL types.
- **Integration role:** Structural contract shared with `.m` implementation and any code accessing sink properties (`layer`, `context`, aspect ratio behavior).
- **Risks:** Manual lifetime management (`gpointer layer`, GL resource fields) is error-prone if state transitions and thread access are not consistent.
- **Study notes:** Track which fields are producer-thread vs draw-thread owned (`next_*`, `stored_*`, `redisplay_texture`) and guarded by `drawing_lock`.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/caopengllayersink.m`
- **Purpose:** Implements `caopengllayersink` element plus a `GstGLSinkBin` wrapper that proxies properties and exposes `layer`.
- **Important symbols/configuration:**  
  Pad template only accepts `video/x-raw(memory:GLMemory), format=RGBA, texture-target=2D`.  
  Properties: `force-aspect-ratio`, read-only `context`, read-only `layer`, `qos`, `last-sample` (bin).  
  Supported APIs filtered to `OPENGL | OPENGL3 | GLES2`.
- **Dependencies:** GStreamer base/video sink APIs, `gstglsinkbin`, GL context/query helpers, QuartzCore (`CAOpenGLLayer`, CATransaction), Objective-C main-thread dispatch.
- **Integration role:** Endpoint sink for GL-memory frames in macOS app embedding scenarios; emits a CoreAnimation layer for host UI tree integration.
- **Risks:**  
  Main-thread requirements for layer creation + GL-thread draw callbacks increase race/deadlock risk.  
  Manual CF/ObjC bridging (`CFRelease`, `__bridge_retained`) must stay balanced.  
  State transitions clear buffers/contexts aggressively; misuse can produce stale texture/sync refs.
- **Study notes:** Read flow in order: `_ensure_gl_setup` → `set_caps`/`prepare`/`show_frame` → draw callback. Locking around `stored_*` and `redisplay_texture` is central.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gltestsrc.c`
- **Purpose:** Implements pattern generators for GL test source rendering directly via shaders/FBO draws.
- **Important symbols/configuration:**  
  Generic shader backend (`SrcShader`) with attribute table, VBO/VAO/index management.  
  Pattern implementations: SMPTE (+snow patch), snow, solid colors, blink, checkers(1/2/4/8), mandelbrot, circular.  
  `src_impls[]` maps `GstGLTestSrcPattern` to lifecycle funcs (`new/init/fill/free`).
- **Dependencies:** `gst-gl` shader/stage APIs, GL function table, `GstGLBaseSrc` time (`running_time`) for animated uniforms.
- **Integration role:** Rendering backend selected by main `gstgltestsrc` element to produce synthetic GL frames for testing, demos, and pipelines.
- **Risks:**  
  Many pattern-specific allocations and shader swaps; leaks/regressions possible if init/free symmetry breaks.  
  Attribute location reuse across shader switches (notably SMPTE snow pass) is subtle.
- **Study notes:** Understand common path first (`_src_shader_*`), then pattern overrides. SMPTE is the richest example (multi-pass, dual shaders, dynamic indices).

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gltestsrc.h`
- **Purpose:** Declares GL test pattern enum and backend function-table contract used by `gltestsrc.c`.
- **Important symbols/configuration:**  
  `GstGLTestSrcPattern` enum includes `MANDELBROT`.  
  `BaseSrcImpl` (source/context/video info) and `SrcFuncs` dispatch table API.
- **Dependencies:** `glib`, forward declaration of `GstGLTestSrc`, includes `gstgltestsrc.h` for concrete types.
- **Integration role:** Interface boundary between public element logic and per-pattern rendering implementations.
- **Risks:** Enum/order changes must remain synchronized with implementation array and any property serialization.
- **Study notes:** This file is small but defines the extensibility seam for adding new patterns.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglalpha.c`
- **Purpose:** GL filter adding alpha channel either uniformly or via chroma keying (green/blue/custom).
- **Important symbols/configuration:**  
  `GstGLAlphaMethod` enum registration.  
  Tunables: `alpha`, target RGB, `angle`, `noise-level`, black/white sensitivity.  
  Two fragment shaders: simple alpha write and YUV-based chroma-key logic.
- **Dependencies:** `GstGLFilter`, GLSL shader creation helpers, base-transform passthrough controls, math (`tan`, `sqrt`).
- **Integration role:** Real-time compositing helper for GL pipelines (e.g., with `glvideomixer`).
- **Risks:**  
  Chroma-key precompute math can become unstable near edge inputs (`kgl`-derived divisions).  
  Shader constants intentionally differ from other conversion paths (`glcolorconvert`), so visual mismatches can occur.
- **Study notes:** Focus on `gst_gl_alpha_update_properties()`; it translates user-space controls into shader uniforms and passthrough mode.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglalpha.h`
- **Purpose:** Declares `GstGLAlpha` object layout and method enum.
- **Important symbols/configuration:**  
  Stores both shader handles and all runtime/keying parameters plus precomputed uniform values (`cb`, `cr`, `kg`, etc.).
- **Dependencies:** GStreamer core/video + `gst-gl`.
- **Integration role:** Shared ABI/type definition for `glalpha` plugin internals and type checks.
- **Risks:** Struct has many coupled fields; updates must keep compute path in `.c` synchronized.
- **Study notes:** Good reference to see which parameters are truly stateful vs derived.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglbumper.c`
- **Purpose:** Implements bump-mapping effect (`glbumper`) using input video texture + external normal map PNG.
- **Important symbols/configuration:**  
  Property `location` for normal map path.  
  Legacy fixed-function + GLSL hybrid shaders (`gl_Vertex`, lights/material, matrix stack, client arrays).  
  Rotating cube mesh with tangent attribute for normal mapping.
- **Dependencies:** `libpng`, OpenGL fixed-function API, `GstGLFilter` FBO helper (`gst_gl_context_use_fbo`).
- **Integration role:** Specialized visual effect element in GL effect chain.
- **Risks:**  
  OpenGL compatibility-profile dependence (`GL_LIGHT*`, client states, `gluLookAt`) limits portability (not GLES).  
  Synchronous file I/O and texture upload on GL init path.  
  Uses `glDeleteTextures` directly instead of vtable in reset path.
- **Study notes:** Useful example of older GL plugin style; contrasts with modern fullscreen-quad shader filters.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglbumper.h`
- **Purpose:** Type/macros and state struct for `GstGLBumper`.
- **Important symbols/configuration:**  
  Holds compiled shader, bump-map texture id/dimensions, filename, rotation angles.
- **Dependencies:** `gstglfilter.h`.
- **Integration role:** State container consumed by bumper effect callbacks.
- **Risks:** Raw GL handles and mutable rotation fields require strict GL-thread lifecycle discipline.
- **Study notes:** Straightforward header; all behavior is in `.c`.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglcolorbalance.c`
- **Purpose:** GL implementation of videobalance-like controls (brightness/contrast/hue/saturation).
- **Important symbols/configuration:**  
  Explicit caps include GL memory RGBA and overlay-composition variants, plus DMA_DRM forms.  
  Precomputes `yuva_balance_matrix` and `yuva_balance_constant` to minimize per-pixel shader work.  
  Implements `GstColorBalance` interface with channels `HUE/SATURATION/BRIGHTNESS/CONTRAST`.
- **Dependencies:** `gst-gl` shaders, `gst/video/colorbalance.h`, base-transform and metadata handling.
- **Integration role:** General-purpose color correction filter in GL pipelines; supports animated/controllable properties.
- **Risks:**  
  Shader generation path varies by texture target (`2D` vs `external-oes`); unsupported targets fail at runtime.  
  Meta passthrough is selective; non-whitelisted meta relies on parent behavior.
- **Study notes:** `_update_yua_uniforms()` is the core derivation; good place to validate math and range behavior.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglcolorbalance.h`
- **Purpose:** Declares `GstGLColorBalance` structure and type.
- **Important symbols/configuration:**  
  Keeps shader pointer, channel list, cached matrix/constant uniforms, and property values.
- **Dependencies:** GStreamer + `gst-gl`.
- **Integration role:** Internal state backing both GObject properties and `GstColorBalance` interface.
- **Risks:** `channels` list ownership must match finalize path to avoid leaks/dangling channel objects.
- **Study notes:** Matrix cache fields reveal intended performance strategy (compute on property change, not per frame).

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglcolorconvertelement.c`
- **Purpose:** Wraps `GstGLColorConvert` utility as a full element (`glcolorconvert`) for caps conversion.
- **Important symbols/configuration:**  
  Uses `GstGLBaseFilter` + `GstBaseTransform` hooks: `transform_caps`, allocation, `prepare_output_buffer`, `fixate_caps`.  
  `passthrough_on_same_caps = TRUE`.
- **Dependencies:** `gst-gl` color convert API (`gst_gl_color_convert_*`), GL context discovery from base filter.
- **Integration role:** Core color-space/format converter in GL pipelines, often between upload/effects/download.
- **Risks:**  
  If `convert` object not created (context/caps issues), returns `NOT_NEGOTIATED`.  
  Header macro mismatch (see `.h`) could break type-cast behavior if used.
- **Study notes:** Main data path is in `prepare_output_buffer` (actual conversion), while `transform()` is intentionally no-op.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglcolorconvertelement.h`
- **Purpose:** Declares `GstGLColorConvertElement`.
- **Important symbols/configuration:**  
  Struct holds parent `GstGLBaseFilter` and `GstGLColorConvert *convert`.
- **Dependencies:** video/memory headers and GL forward declarations.
- **Integration role:** Type definition consumed by plugin registration and implementation.
- **Risks:** `GST_GL_COLOR_CONVERT_ELEMENT_CLASS` macro appears to cast with `GST_TYPE_GL_DISPLAY` instead of its own type macro; likely typo and potential compile/runtime issue if macro is used.
- **Study notes:** Check for downstream usage of the class macro; bug may be latent if rarely referenced.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglcolorscale.c`
- **Purpose:** Simple GL scaler (`glcolorscale`) using default shader/fullscreen render path.
- **Important symbols/configuration:**  
  No user properties.  
  Creates default shader in `gl_start`; copies/scales frame in `filter_texture`.  
  Custom `transform_meta` handles size-sensitive meta via video scale transform quark.
- **Dependencies:** `GstGLFilter`, `GstVideoMeta` transform helpers.
- **Integration role:** Hardware scaling stage for GL textures (historically named for removed color-convert behavior).
- **Risks:**  
  Minimal logic; any shader/context init failure makes element unusable.  
  Metadata propagation depends on tag checks; uncommon meta may bypass custom transform.
- **Study notes:** Good baseline reference for minimal modern GL filter element lifecycle.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstglcolorscale.h`
- **Purpose:** Type definition for `GstGLColorscale`.
- **Important symbols/configuration:**  
  Struct only stores parent filter + shader pointer.
- **Dependencies:** GStreamer video + `gstglfilter`.
- **Integration role:** State holder for colorscale runtime.
- **Risks:** None beyond standard shader lifecycle handling.
- **Study notes:** Minimal header; behavior entirely in `.c`.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstgldeinterlace.c`
- **Purpose:** Deinterlacing GL filter with selectable shader method (`vfir` blur or `greedyh` motion-adaptive).
- **Important symbols/configuration:**  
  Property `method` mapped to internal callback function pointer.  
  Caches shaders in `shaderstable` hash by name.  
  Keeps previous frame (`prev_buffer`/`prev_tex`) for motion-adaptive path.
- **Dependencies:** `gst-gl` shader API, `GstGLFilter` render-to-target flow, GLSL fragments embedded in source.
- **Integration role:** Interlaced-video post-processing stage for GL RGBA streams.
- **Risks:**  
  `prev_tex` references memory from previous buffer; correctness depends on `prev_buffer` lifetime handling.  
  Shader cache insertion uses static string keys; safe here but assumes immutable keys and single ownership model.
- **Study notes:** Compare `filter_texture` + `filter` flow: render first, then update previous buffer state.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstgldeinterlace.h`
- **Purpose:** Declares deinterlace type and instance state.
- **Important symbols/configuration:**  
  Contains current callback, shader hash table, previous frame refs, current method enum value (as `gint`).
- **Dependencies:** `gstglfilter.h`; macro helper `USING_OPENGL`.
- **Integration role:** Shared state contract for deinterlace implementation.
- **Risks:** `current_method` stored as plain int (not strongly typed enum), so invalid assignments are possible if unchecked.
- **Study notes:** Footer comment guard name mismatch (`_GST_GLFILTERLAPLACIAN_H_`) is cosmetic but indicates legacy copy/paste.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstgldifferencematte.c`
- **Purpose:** Background subtraction effect: capture/supply background, compute difference matte, blur mask, composite replacement background.
- **Important symbols/configuration:**  
  Property `location` triggers background reload.  
  Multi-pass pipeline uses 4 shaders: difference, horizontal blur, vertical blur, interpolation; plus identity shader.  
  Gaussian kernel precomputed (`fill_gaussian_kernel(..., 7, 30.0)`).
- **Dependencies:** `libpng` for background image loading, GL memory allocator APIs, effect shader sources from `effects/gstgleffectssources.h`.
- **Integration role:** Chroma/difference-style compositing effect in GL effect chains.
- **Risks:**  
  PNG loading and heap allocations are manual; failure paths must free correctly.  
  Background replacement texture dimensions may differ from stream dimensions; blending assumptions rely on shader behavior.  
  Potentially expensive multi-pass per frame.
- **Study notes:** Execution path is explicit in `gst_gl_differencematte_filter_texture()`; easiest entry point for understanding pass order.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstgldifferencematte.h`
- **Purpose:** Type/state definition for difference matte filter.
- **Important symbols/configuration:**  
  Tracks identity + 4 effect shaders, background file/pixbuf, saved/new/mid GL textures, current input texture, gaussian kernel.
- **Dependencies:** `gstglfilter.h`.
- **Integration role:** State backbone for multi-pass difference-matte pipeline.
- **Risks:** Multiple GL memory handles + raw `pixbuf` pointer demand strict start/stop/finalize cleanup ordering.
- **Study notes:** `bg_has_changed` flag is key for lazy background reload semantics.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstgldmabufbufferpool.c`
- **Purpose:** Implements GL buffer pool that wraps buffers from a backing DMA-Buf pool into GL/EGL-backed `GstGLMemory` buffers.
- **Important symbols/configuration:**  
  Private state keeps backing pool/caps, GL allocation params, DRM format info, EGL image cache, optional GL sync meta flag.  
  `set_config()` enforces alignment defaults (stride align 256) and syncs config to backing pool.  
  `acquire_buffer()` imports dmabuf planes as EGLImages (direct/indirect path), sets up GL memory on GL thread, attaches parent-buffer meta.
- **Dependencies:** DMA-Buf allocator APIs, `gst-gl` memory/sync/context APIs, EGL image/cache (`gsteglimage*`), DRM caps info.
- **Integration role:** Bridge enabling efficient zero-copy-ish DMABuf → GL texture workflow in modern Linux pipelines.
- **Risks:**  
  Alignment assumptions are hardcoded for AMD/Mali comments; could be suboptimal on other hardware.  
  Cache coherence and EGLImage lifetime tied to dmabuf memory identity; misuse can leak or stale-cache.  
  Failure in GL-thread setup results in dropped buffers; caller must handle flow errors.
- **Study notes:** Follow `set_config` and `acquire_buffer` closely; that is where import policy, sync-meta policy, and pool interoperability are defined.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/gl/gstgldmabufbufferpool.h`
- **Purpose:** Public declaration for GL-DMABuf buffer pool API (since 1.26).
- **Important symbols/configuration:**  
  Declares final type `GstGLDMABufBufferPool`, constructor `gst_gl_dmabuf_buffer_pool_new()`, helper probes `gst_is_gl_dmabuf_buffer()`, and unwrap API.
- **Dependencies:** `gstglbufferpool.h`.
- **Integration role:** Consumer-facing API for components needing GL-wrapped dmabuf pools and unwrapping support.
- **Risks:** `gst_gl_dmabuf_buffer_unwrap()` semantics depend on parent-buffer meta presence; callers must handle NULL gracefully.
- **Study notes:** Header confirms intended usage pattern: wrap dmabuf pool at allocation boundary, unwrap when downstream needs raw dmabuf again.

