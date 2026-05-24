# Research: sources/multimedia/gstreamer/girs/GstGL-1.0.gir

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/gstreamer/girs/GstGL-1.0.gir`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GstGL-1.0.gir/chunk-29b5fa7bd20f-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GstGL-1.0.gir/chunk-29b5fa7bd20f-00002-of-00003_research.md` |
| 3 | 524288-770070 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GstGL-1.0.gir/chunk-29b5fa7bd20f-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-29b5fa7bd20f-00001-of-00003`

### CHUNK: `sources/multimedia/gstreamer/girs/GstGL-1.0.gir` (bytes `0-262144`, part 1/3)

**Purpose**
- Auto-generated GObject Introspection Repository (GIR) metadata for `gstreamer-gl-1.0` (`libgstgl-1.0.so.0`).
- Defines the public `GstGL` API surface for language bindings (types, methods, vfuncs, ownership rules, versions, signals, enums/bitfields/constants).
- This chunk covers core GL infrastructure: context/display/threading, GL memory/allocators/pools, base element classes, and color conversion/filter primitives.

**Important symbols and configuration**
- Core constants/caps options: `CAPS_FEATURE_MEMORY_GL_MEMORY`, `CAPS_FEATURE_MEMORY_GL_BUFFER`, GL texture-target buffer-pool options, sync-meta option.
- API selection and conversion: `GLAPI` bitfield with `from_string`/`to_string`.
- Context/dislay env controls (documented in `GLContext`/`GLDisplay` docs): `GST_GL_API`, `GST_GL_PLATFORM`, `GST_GL_CONFIG`, `GST_GL_WINDOW`.
- Context lifecycle and thread model: `GLContext` (`create`, `destroy`, `activate`, `thread_add`, `get_proc_address`, config request/get, sharing checks).
- Display lifecycle/integration: `GLDisplay` (`create_context`, `ensure_context`, `create_window`, `filter_gl_api`, `create-context` signal).
- Memory stack:
  - `GLAllocationParams` + copy/free callbacks.
  - `GLBaseMemory` / `GLBaseMemoryAllocator` virtual function set (`alloc/create/map/unmap/copy/destroy`).
  - `GLBuffer`, `GLBufferAllocator`, `GLBufferPool`, `GLBufferAllocationParams`.
- Element base classes for GL pipeline stages:
  - `GLBaseFilter`, `GLBaseSrc`, `GLBaseMixer` (+ pad/class structs, `supported_gl_api` fields).
  - `GLFilter` for single-in/single-out texture/FBO processing (`filter_texture`, `render_to_target`, fullscreen quad helper).
  - `GLColorConvert` utility object (`transform_caps`, `fixate_caps`, `set_caps`, `perform`, shader-string helpers).
- Error domains and flags: `GLContextError`, `GLBaseMemoryError`, `GLBaseMemoryTransfer`, `GLConfigCaveat`, `GLConfigSurfaceType`, `GLDisplayType`, `GLDrmFormatFlags`.
- Chunk ends mid-`GLFormat` enum; coverage is partial.

**Dependencies**
- GIR includes: `Gst 1.0`, `GstBase 1.0`, `GstVideo 1.0`.
- Heavy use of `GObject`/`GLib` concepts: GTypes, callbacks, `GDestroyNotify`, `GThread`, `GMainContext`, signals, `GError` quarks.
- OpenGL platform abstraction dependencies implied: EGL/GLX/WGL/CGL/EAGL, platform windows/displays.

**Integration role**
- Acts as the contract consumed by PyGObject/JS/etc bindings; ownership annotations (`transfer-ownership`, nullable, scope) are critical for safe marshaling.
- Bridges GStreamer negotiation/allocation to GPU-backed paths (caps features, bufferpool options, allocator vfuncs).
- Provides standardized base classes so plugin elements can implement GL behavior without redoing context and threading plumbing.

**Risks / sharp edges**
- Thread affinity is explicit: many operations require a current GL context and/or GL thread; misuse can cause subtle runtime failures.
- Ownership semantics are dense; binding generators or manual wrapper code can leak/free incorrectly if annotations are misread.
- Runtime behavior depends on environment variables and platform backend availability; portability/debug reproducibility risk.
- Wrapped contexts (`new_wrapped`) have lifetime and sharing constraints; docs note sharing limitations for wrapped contexts.
- Locking requirements are called out for several `GLDisplay` methods (“object lock held”); misuse can race.
- Deprecated API present (`find_window` deprecated in 1.18), so consumers should migrate to `retrieve_window`.

**Study notes**
- Treat this GIR as generated interface metadata, not implementation logic; follow referenced C headers/sources for behavior details.
- For downstream research, map each base class to actual plugin subclasses to understand concrete execution paths.
- In next chunks, continue from `GLFormat` onward and reconcile additional enums/types with shader/memory negotiation paths.

### Chunk 2: `chunk-29b5fa7bd20f-00002-of-00003`

## `sources/multimedia/gstreamer/girs/GstGL-1.0.gir` (chunk `29b5fa7bd20f-00002-of-00003`)

### Purpose
This chunk captures the core **GstGL runtime API surface** for memory/resources, shader pipeline, upload path, and synchronization in GStreamer’s GL stack. It is introspection metadata, so it documents ABI contracts, thread/context requirements, and feature/version availability rather than implementation logic.

### Important symbols and configuration
- `GstGLFormat` helpers: `from_video_info`, `is_supported`, `n_components`, `type_from_sized_gl_format`, `type_n_bytes`.
- `GstGLFramebuffer`: create/bind/attach/draw workflows; explicit note that framebuffers are **not shareable across GL contexts**.
- `GstGLMemory` and allocators:
  - Memory object fields: `tex_id`, `tex_target`, `tex_format`, `info`, alignment/plane metadata.
  - Data-path methods: `copy_into`, `copy_teximage`, `read_pixels`, `texsubimage`.
  - Global init gate: `gst_gl_memory_init_once`.
  - Allocators: `GstGLMemoryAllocator`, `GstGLMemoryPBOAllocator`.
- `GstGLMemoryPBO`: PBO-backed transfer helpers (`upload_transfer`, `download_transfer`, `copy_into_texture` with `respecify` behavior).
- `GstGLMixer` (since 1.24): abstract RGBA texture mixer with vfuncs `process_buffers` and `process_textures`; helper to add default RGBA pad templates.
- `GstGLOverlayCompositor`: upload/draw/free overlays; `yinvert` property.
- Platform/API description:
  - `GstGLPlatform` bitfield (`EGL`, `GLX`, `WGL`, `CGL`, `EAGL`, `ANY`) with string conversion helpers.
- Query/timing:
  - `GstGLQuery`, `GstGLQueryType` (`TIME_ELAPSED`, `TIMESTAMP`), lifecycle (`init/start/end/result/free`).
- Renderbuffer path:
  - `GstGLRenderbuffer`, `GstGLRenderbufferAllocationParams`, allocator classes.
- GLSL subsystem:
  - Error domain `GstGLSLError`, profile/version enums, parse/stringify helpers.
  - `GstGLSLStage`: stage creation, set source strings, compile, inspect handle/type/version/profile.
  - `GstGLShader`: construct/link/attach/detach/use; large uniform setter surface (`1f/2f/...`, matrices, vector variants).
  - Shader-string helpers for defaults and precision (`external-oes`, default fragment, highest precision).
- Sync and texture target:
  - `GstGLSyncMeta` for GL/CPU/context synchronization callbacks and helper methods.
  - `GstGLTextureTarget` enum (`2D`, `RECTANGLE`, `EXTERNAL_OES`) with GL/string/buffer-pool conversions.
- Upload path:
  - `GstGLUpload`: caps transform/fixate/set, propose allocation, perform upload.
  - `GstGLUploadReturn`: `DONE`, `ERROR`, `UNSUPPORTED`, `RECONFIGURE`, private `UNSHARED_GL_CONTEXT`.
- Video allocation contracts:
  - `GstGLVideoAllocationParams` constructors for new/wrapped data/wrapped GL handle/wrapped texture; copy/free/init helpers.

### Dependencies
- Heavy coupling to GStreamer core/video types: `GstBuffer`, `GstCaps`, `GstQuery`, `GstAllocationParams`, `GstVideoInfo`, `GstVideoAlignment`, `GstMeta`.
- Requires a valid `GstGLContext` almost everywhere; many APIs explicitly require **current GL thread/context**.
- Depends on OpenGL/GLSL capability matrix (API/profile/version/extensions), reflected in support-check and enum conversion APIs.

### Integration role
- Defines the bridge between:
  - negotiated media formats/caps and GL texture/renderbuffer allocation,
  - CPU memory and GPU memory transfer/upload/download,
  - shader stage/program management for GL-based effects/mixers,
  - cross-context/CPU synchronization (`GstGLSyncMeta`) in multi-element pipelines.
- Serves as the introspection contract used by bindings and plugin authors for GL-capable elements.

### Risks and gotchas
- Context/thread correctness is critical; many methods are invalid outside the creating/current GL context.
- Resource shareability assumptions can break pipelines (notably `GstGLFramebuffer` non-shareable).
- Upload and memory wrapping paths (`wrapped_data`, `wrapped_gl_handle`, `wrapped_texture`) are ownership-sensitive (`notify`, `user_data`).
- `EXTERNAL_OES`/platform/profile mismatches can cause shader or upload incompatibilities.
- `GstGLUploadReturn` includes reconfigure/unsupported states that must be handled, not treated as generic failure.

### Study notes
- Read this chunk as **API topology**: memory model (`GLMemory*`) -> processing (`GLMixer`/`GLShader`) -> transfer (`GLUpload`) -> sync (`GLSyncMeta`).
- Track version tags (`1.8`, `1.10`, `1.16`, `1.24`) to avoid using unavailable APIs on older runtimes.
- For implementation follow-up, prioritize corresponding C files referenced in docs: `gstglmemory.c`, `gstglshader.c`, `gstglmixer.c`, `gstglupload.c`, `gstglsyncmeta.c`.

### Chunk 3: `chunk-29b5fa7bd20f-00003-of-00003`

### `sources/multimedia/gstreamer/girs/GstGL-1.0.gir` (chunk `29b5fa7bd20f-00003-of-00003`)

**Purpose**
- This chunk is the tail of the GObject-Introspection GIR for GStreamer GL (`GstGL`), describing API surface (types, methods, constants, macros, ownership annotations, versions) rather than implementation logic.
- It focuses on high-level GL video conversion (`GLViewConvert`), windowing abstraction (`GLWindow`), GL memory/buffer utilities, format/conversion helpers, and context negotiation helpers.

**Important symbols and configuration**
- `GLViewConvert` class: stereoscopic/multiview conversion via shaders; lifecycle is `set_context` + `set_caps` + `perform/get_output`, with reset/reconfigure knobs and mode/flag override properties.
- `GLWindow` abstract class + `GLWindowClass` vfunc table: runloop, draw, resize, surface/handle management, event forwarding, sync/async cross-thread message dispatch (`send_message*`), and callbacks/signals (`key-event`, `mouse-event`, `scroll-event`, `window-handle-changed`).
- `GLWindowError` enum + quark function: structured error domain for window failures.
- Allocation/config constants: `GL_ALLOCATION_PARAMS_*`, allocator names (`GLMemory`, `GLBuffer`, `GLRenderbuffer`, etc.), `MAP_GL` mapping flag semantics.
- GL/GLSL/platform conversion helpers: `gl_api_*`, `gl_platform_*`, `glsl_*`, format and target mappers (`gl_texture_target_*`, `gl_format_*`, swizzle helpers).
- Context/display plumbing helpers: `gl_ensure_element_data`, `gl_handle_set_context`, `gl_handle_context_query`, `context_{get,set}_gl_display`.
- Versioning metadata is significant (`since 1.4/1.6/1.18/1.20/1.24/1.26/1.28`), indicating feature availability boundaries.

**Dependencies and coupling**
- Heavy coupling to `Gst`, `GstVideo`, `GLib/GObject`, and platform GL backends (EGL/GLX/WGL/CGL/EAGL).
- GIR annotations encode ownership/nullable/scope behavior used by language bindings.
- Many APIs are `moved-to` newer namespaced methods; macro-heavy type checks/casts remain `introspectable="0"` (C-facing only).

**Integration role**
- Serves as the binding contract for GL-capable elements/plugins: caps negotiation, memory allocation strategy, context propagation, and thread-safe window-thread execution.
- Bridges CPU/GPU interop and negotiated caps details (formats, texture targets, dmabuf DRM format transforms) into reusable helper calls.

**Risks / gotchas**
- Ownership-transfer mistakes are easy (`transfer-ownership="full"` on several params/returns, async destroy callbacks).
- Threading hazards around `GLWindow` message APIs and callback lifetime.
- Platform-conditional behavior: some helpers only succeed for EGL contexts (dmabuf transforms).
- Feature drift across versions: using newer methods/properties without runtime guards can break older stacks.
- GIR doc/annotation quality varies (typos, repeated docs), so binding users should verify against headers/C sources for edge behavior.

**Study notes**
- Treat this as API map, not behavior spec; pair with referenced C files (`gstglwindow.c`, `gstglviewconvert.c`, `gstglutils.c`, `gstglformat.c`) for semantics.
- Build a quick matrix while reading: API family, thread affinity, ownership model, and required context state (`display/context/caps`) before call.
- Prioritize `GLViewConvert`, `GLWindow`, and context helpers first; they are the core integration choke points for GL pipelines.
