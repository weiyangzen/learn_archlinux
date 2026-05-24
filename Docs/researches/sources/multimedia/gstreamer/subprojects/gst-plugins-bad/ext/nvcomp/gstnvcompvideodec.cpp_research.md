# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/nvcomp/gstnvcompvideodec.cpp

Source group: `group-024292-cf2031df88fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/nvcomp/gstnvcomp.cpp`
- **Purpose:** Defines shared nvCOMP method enum metadata for GObject/GStreamer type system.
- **Important symbols/config:** `nvcomp_methods[]`, `gst_nv_comp_method_get_type()`, `gst_nv_comp_method_to_string()`.
- **Dependencies:** GLib type system (`GType`, `g_enum_register_static`), C++ `std::once_flag` for thread-safe one-time registration.
- **Integration role:** Used by encoder/decoder properties and method-to-string mapping across plugin.
- **Risks:** `gst_nv_comp_method_to_string()` relies on enum ordinal/index alignment with `nvcomp_methods[]`; future enum reordering would break mapping.
- **Study notes:** Simple but central ABI surface; keep enum order stable.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/nvcomp/gstnvcomp.h`
- **Purpose:** Common nvCOMP plugin header for method enum, type declaration, and batched header constants.
- **Important symbols/config:** `GstNvCompMethod`, `GST_TYPE_NV_COMP_METHOD`, `GST_NV_COMP_HEADER_VERSION`, `GST_NV_COMP_HEADER_MIN_SIZE`.
- **Dependencies:** GStreamer core/video, GstCUDA, nvCOMP SDK (`<nvcomp.h>`), optional Win32 headers.
- **Integration role:** Shared contract between `nvcompvideoenc` and `nvcompvideodec`, especially custom batched bitstream header format.
- **Risks:** Header constants define wire format expectations; version mismatch between encoder/decoder implementations will fail decode.
- **Study notes:** `GST_NV_COMP_HEADER_MIN_SIZE` is fixed-size guard for parser sanity checks.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/nvcomp/gstnvcompvideodec.cpp`
- **Purpose:** Implements `GstVideoDecoder` that decompresses `video/x-nvcomp*` streams into raw video using CUDA + nvCOMP.
- **Important symbols/config:**
  - Pad caps: sink accepts `video/x-nvcomp` and method-specific mime types; src supports system/CUDA/GL memory.
  - `DecoderTask`: owns CUDA allocations and batched decompression buffers.
  - `BatchedDecompBase` + template wrapper for nvCOMP C batched APIs.
  - Key vfuncs: `open/close`, `set_format`, `negotiate`, `decide_allocation`, `handle_frame`.
  - Custom header parser: `gst_nv_comp_video_dec_parse_header()`.
- **Dependencies:** GStreamer video base classes, GstCUDA APIs, nvCOMP C++ manager factory + batched C APIs, optional GstGL interop.
- **Integration role:** Downstream half of plugin pair; consumes encoder-produced payloads (including custom batched header framing) and outputs raw frames compatible with GPU or CPU pipelines.
- **Risks:**
  - Heavy manual CUDA memory lifecycle; error-path coverage is critical.
  - Batched path does not appear to read/validate per-chunk `device_statuses` after decompress.
  - `close()` clears `gl_context` twice and does not explicitly clear `gl_display` (likely cleanup bug/typo).
  - Header parsing trusts 32-bit fields; malformed inputs could drive large allocations.
- **Study notes:** Negotiation logic prefers CUDA memory when peer supports compatible format, else GL interop, else system memory. Data movement paths are optimized for tiled/planar formats.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/nvcomp/gstnvcompvideodec.h`
- **Purpose:** Public type declaration for decoder element.
- **Important symbols/config:** `GST_TYPE_NV_COMP_VIDEO_DEC`, `G_DECLARE_FINAL_TYPE(..., GstVideoDecoder)`.
- **Dependencies:** GStreamer/video + shared `gstnvcomp.h`.
- **Integration role:** Enables element registration and type-safe casting.
- **Risks:** Minimal; mostly boilerplate API surface.
- **Study notes:** No properties declared here; behavior is caps-driven.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/nvcomp/gstnvcompvideoenc.cpp`
- **Purpose:** Implements `GstVideoEncoder` performing lossless nvCOMP compression, with optional batched mode and async worker thread.
- **Important symbols/config:**
  - Properties: `method`, `deflate-algo`, `bitcomp-algo`, `data-type`, `chunk-size`, `batched`, `async-depth`.
  - Enums registered as plugin API types (`gst_type_mark_as_plugin_api`).
  - `EncoderTask`: per-slot CUDA buffers/event; reused via input/output queues.
  - `BatchedCompBase` + template wrapper for nvCOMP batched compress APIs.
  - Threading model: `handle_frame()` submits work, `gst_nv_comp_video_enc_thread_func()` finalizes output buffers.
  - Batched custom header writing mirrors decoder parser fields/order.
- **Dependencies:** GstVideoEncoder base, GstCUDA, nvCOMP C++ managers and batched C++ wrappers, STL threading primitives, optional GstGL interop.
- **Integration role:** Upstream producer of `video/x-nvcomp*` compressed payloads for storage/transit and decoder reconstitution.
- **Risks:**
  - Concurrency complexity (queues, condvars, stream unlock/relock) can deadlock/regress under edge flow conditions.
  - Similar cleanup typo in `close()` (`gl_context` cleared twice; `gl_display` not explicitly cleared).
  - Batched framing uses 32-bit chunk size fields; extremely large frames/chunks could overflow protocol fields.
  - Compression status uses global nvCOMP return, but no per-chunk quality/status inspection.
- **Study notes:** Method selection strongly shapes mime type + algorithm options; chunk size is clamped per codec-specific bounds before allocation/configuration.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/nvcomp/gstnvcompvideoenc.h`
- **Purpose:** Public type declaration for encoder element.
- **Important symbols/config:** `GST_TYPE_NV_COMP_VIDEO_ENC`, `G_DECLARE_FINAL_TYPE(..., GstVideoEncoder)`.
- **Dependencies:** GStreamer/video + shared `gstnvcomp.h`.
- **Integration role:** Registration/casting surface for `nvcompvideoenc`.
- **Risks:** Minimal header-only declaration.
- **Study notes:** Actual tunables are implemented as GObject properties in `.cpp`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/nvcomp/meson.build`
- **Purpose:** Build wiring for nvCOMP plugin library within `gst-plugins-bad`.
- **Important symbols/config:**
  - Sources/headers lists and plugin-doc source registration.
  - Build option gate: `get_option('nvcomp')`, host OS restriction (Linux/Windows).
  - SDK path discovery: `nvcomp-sdk-path` option or `NVCOMP_SDK_PATH` env var.
  - Required libs: `nvcomp`, `nvcomp_bitcomp`, `nvcomp_gdeflate`.
  - Conditional `-DHAVE_GST_GL` when `gstgl_dep` found.
  - Compiles as C++17 shared plugin `gstnvcomp`.
- **Dependencies:** Meson, Python for env probe, gstcuda/gstgl deps, CUDA stub include handling.
- **Integration role:** Controls whether plugin is built, and how it links against external nvCOMP SDK layout.
- **Risks:** Build silently `subdir_done()` on missing optional deps unless explicitly enabled; can mask why feature is absent.
- **Study notes:** Explicit enable (`-Dnvcomp=enabled`) turns missing SDK/deps into hard errors.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/nvcomp/plugin.cpp`
- **Purpose:** GStreamer plugin entrypoint and element registration.
- **Important symbols/config:** `plugin_init()`, `gst_cuda_load_library()` guard, registers `nvcompvideodec` and `nvcompvideoenc`, `GST_PLUGIN_DEFINE`.
- **Dependencies:** GStreamer plugin API, GstCUDA loader, encoder/decoder type declarations.
- **Integration role:** Runtime binding layer that exposes elements to `gst-inspect` / pipelines.
- **Risks:** If CUDA library missing, plugin initializes with warning but no usable elements; runtime behavior depends on deployment packaging.
- **Study notes:** Declares plugin availability since GStreamer `1.26` via docs comment.

