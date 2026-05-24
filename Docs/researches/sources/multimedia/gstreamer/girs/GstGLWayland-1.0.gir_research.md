# Research: sources/multimedia/gstreamer/girs/GstGLWayland-1.0.gir

Source group: `group-023717-4f9de2040591`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/girs/GstDxva-1.0.gir`

- **Purpose:** GI surface for GStreamer’s DXVA codec layer (`gstreamer-dxva-1.0`, `libgstdxva-1.0.so.0`), exposing abstract decoder contracts for hardware-accelerated video decode paths.
- **Important symbols/config:**
  - Namespace `GstDxva` (v1.0), mostly added in `version="1.24"`.
  - Abstract decoder classes: `DxvaAV1Decoder`, `DxvaH264Decoder`, `DxvaH265Decoder`, `DxvaMpeg2Decoder`, `DxvaVp8Decoder`, `DxvaVp9Decoder`.
  - Shared vfunc pattern: `configure`, `new_picture`, `start_picture`, `end_picture` (often `introspectable="0"`), `output_picture`, `get_picture_id`; some codecs also expose `duplicate_picture`.
  - `DxvaDecodingArgs` record carries raw parameter buffers (`gpointer` + size fields) for picture/slice/bitstream/IQ matrix payloads.
  - `DxvaCodec` enum (`NONE`..`AV1`, `LAST`) and helper `dxva_codec_to_string()`.
  - MPEG-2-specific method: `disable_postproc()`.
- **Dependencies:** `Gst`, `GstCodecs`, `GstVideo`; ties codec parser/DPB abstractions (`GstCodecPicture`) to DXVA submission args.
- **Integration role:** Defines the subclassing ABI that concrete platform decoders implement; this GIR is the typed contract between generic codec logic and backend-specific DXVA execution.
- **Risks:**
  - Several critical hooks are non-introspectable (`end_picture`, many macros), limiting language-binding completeness.
  - `DxvaDecodingArgs` uses untyped pointers/sizes, so lifetime/layout mismatches are easy to introduce in C.
  - `picture_id` is `guint8`; implementers must avoid ID reuse/collision bugs.
- **Study notes:** Follow the referenced headers (`gstdxva*decoder.h`, `gstdxvatypes.h`, `gstdxvautils.h`) to map each vfunc to actual backend implementations and ownership rules.

---

### FILE: `sources/multimedia/gstreamer/girs/GstGLEGL-1.0.gir`

- **Purpose:** EGL-specific GL integration API (`gstreamer-gl-egl-1.0`, `libgstgl-1.0.so.0`) for display/context management and zero-copy image/memory interop.
- **Important symbols/config:**
  - `EGLImage` (`GstEGLImage`) miniobject with constructors/importers/exporters:
    - `new_wrapped`, `from_dmabuf`, `from_dmabuf_direct`, `from_dmabuf_direct_target` (1.18), `from_dmabuf_direct_target_with_dma_drm` (1.24), `from_texture`, `export_dmabuf`, `get_image`, `can_emulate` (1.26).
  - `EGLImageDestroyNotify` callback controls wrapped-image cleanup.
  - `GLDisplayEGL` with constructors `new`, `new_surfaceless` (1.24), `new_with_egl_display`, plus `from_gl_display`, `get_from_native`, `set_foreign` (1.26).
  - `GLDisplayEGLDevice` (1.18) for `EGLDeviceEXT`-based displays.
  - `GLMemoryEGL`, `GLMemoryEGLAllocator`, `GLMemoryEGL.init_once`, and `is_gl_memory_egl`.
  - Legacy free functions remain as aliases with `moved-to` annotations toward methods.
- **Dependencies:** `Gst`, `GstBase`, `GstGL`, `GstVideo`, EGL headers; explicit use of `GstVideoInfo` / `GstVideoInfoDmaDrm` and DMABuf metadata.
- **Integration role:** Core bridge for Linux GPU pipelines: imports DMABuf into EGL/GL textures, enables format emulation fallback, and manages EGL display ownership in mixed app/GStreamer environments.
- **Risks:**
  - Foreign display ownership is delicate (`set_foreign`): wrong lifecycle policy can cause double-terminate or use-after-terminate.
  - DMABuf plane/fd/offset/count mismatches can fail import or corrupt rendering.
  - API evolution (`moved-to`, version-gated symbols) can create binding compatibility issues across GStreamer versions.
- **Study notes:** Pick importer by data model: per-plane shader conversion (`from_dmabuf`) vs direct DRM format import (`*_direct*`); verify context is truly EGL before calling these APIs.

---

### FILE: `sources/multimedia/gstreamer/girs/GstGLWayland-1.0.gir`

- **Purpose:** Wayland display backend bindings for GstGL (`gstreamer-gl-wayland-1.0`, `libgstgl-1.0.so.0`).
- **Important symbols/config:**
  - `GLDisplayWayland` subclass of `GstGL.GLDisplay`.
  - Constructors: `new(name)` (connect by display name), `new_with_display(wl_display*)` (wrap existing display).
  - Exposed struct fields include Wayland objects (`wl_display`, `wl_registry`, `wl_compositor`, `wl_subcompositor`, `wl_shell`) plus `foreign_display`.
- **Dependencies:** `Gst`, `GstBase`, `GstGL`, `GstVideo`, Wayland client types (`wl_*`).
- **Integration role:** Platform-specific display provider used by GL/EGL elements when running on Wayland compositors.
- **Risks:**
  - Raw Wayland pointer fields imply strict external lifetime/threading discipline.
  - Presence of `wl_shell` indicates protocol-era sensitivity; compositor feature availability may vary.
- **Study notes:** Check `gstgldisplay_wayland.c` for how registry binding and foreign-display ownership are actually enforced.

---

### FILE: `sources/multimedia/gstreamer/girs/GstGLX11-1.0.gir`

- **Purpose:** X11 display backend bindings for GstGL (`gstreamer-gl-x11-1.0`, `libgstgl-1.0.so.0`).
- **Important symbols/config:**
  - `GLDisplayX11` subclass of `GstGL.GLDisplay`.
  - Constructors: `new(name)` (via X display name), `new_with_display(Display*)` but marked `introspectable="0"`.
  - Internal fields include `name`, `Display*`, `xcb_connection_t*`, `foreign_display`.
- **Dependencies:** `Gst`, `GstBase`, `GstGL`, `GstVideo`, X11/XCB native types.
- **Integration role:** X11-side display adapter for GL pipelines; allows either GStreamer-created or externally provided X display handles.
- **Risks:**
  - Non-introspectable constructor and opaque native C types reduce usability from GI-based languages.
  - Ownership of wrapped native display must be coordinated with `foreign_display` semantics to avoid lifetime bugs.
- **Study notes:** For binding-heavy usage, `new(name)` is safer than native pointer wrapping; inspect C headers/source for explicit ownership/thread guarantees.

