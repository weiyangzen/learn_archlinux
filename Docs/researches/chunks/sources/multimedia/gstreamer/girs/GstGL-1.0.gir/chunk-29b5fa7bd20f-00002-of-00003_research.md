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
