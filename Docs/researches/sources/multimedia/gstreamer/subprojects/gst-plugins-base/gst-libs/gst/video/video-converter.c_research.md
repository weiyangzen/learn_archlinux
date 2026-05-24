# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-converter.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-converter.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-converter.c/chunk-403d99b11eb8-00001-of-00002_research.md` |
| 2 | 262144-288020 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-converter.c/chunk-403d99b11eb8-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-403d99b11eb8-00001-of-00002`

## CHUNK Notes: `video-converter.c` (bytes 0–262144, partial file)

### Purpose
This chunk implements the core of `GstVideoConverter`: a configurable, multi-threaded video-frame conversion engine that can combine unpack/pack, chroma resampling, colorspace matrix conversion, gamma remap, scaling, alpha handling, dithering, and border fill.  
It also contains many format-specific fast paths to avoid the generic pipeline cost.

### Important Symbols and Configuration
- Main state object: `struct _GstVideoConverter`
- Pipeline stage caches: `GstLineCache` chain (`unpack_lines`, `upsample_lines`, `convert_lines`, `pack_lines`, etc.)
- Parallel execution:
  - `GstParallelizedTaskRunner`
  - `gst_parallelized_task_runner_run()/finish()/join()`
  - Supports async mode via `GST_VIDEO_CONVERTER_OPT_ASYNC_TASKS`
- Color conversion math:
  - `MatrixData`, matrix helpers (`color_matrix_*`)
  - `prepare_matrix()` selects optimized execution (`orc`, table, AYUV->RGB shortcut, or 16-bit path)
- Gamma remap:
  - `GammaData`
  - `setup_gamma_decode()/setup_gamma_encode()`
- Option defaults/macros:
  - Border, alpha mode/value, matrix/gamma/primaries/chroma modes
  - Resampler and dither method/taps/quantization
- Runtime config ingestion:
  - `gst_video_converter_set_config()`
  - `gst_video_converter_init_from_config()` validates/normalizes crop/output rects and colorimetry assumptions

### Dependencies
- GLib/GObject primitives (`GMutex`, `GPtrArray`, alloc helpers, `GstStructure`)
- GStreamer base/video APIs:
  - `GstVideoInfo`, `GstVideoFrame`, format info helpers
  - `GstVideoScaler`, `GstVideoChromaResample`, `GstVideoDither`
  - `GstTaskPool` / `GstSharedTaskPool`
- ORC-accelerated kernels via `video-orc.h` (`video_orc_convert_*`, splat/mem ops, planar chroma resamplers)

### Integration Role
- Entry points in this chunk:
  - `gst_video_converter_new_with_pool()`, `gst_video_converter_new()`
  - `gst_video_converter_frame()` and async `gst_video_converter_frame_finish()`
  - `gst_video_converter_free()`, config get/set
- Two execution models are visible:
  - Generic staged line-cache pipeline (`video_converter_generic`)
  - Fast-path transform table (`transforms[]`) with per-format direct converters
- Fast paths are selected by `video_converter_lookup_fastpath()` (declared here, body likely later in file).

### Risks and Maintenance Concerns
- Concurrency complexity:
  - Async mode returns before completion; caller must always pair with `frame_finish()`.
  - Shared queues + manual join loop make correctness sensitive to task lifecycle.
- Many magic constants/heuristics:
  - `prev->n_lines = 5` in up/downsample chain
  - “200 lines” thread split heuristic
- Large surface for edge-case bugs:
  - Interlaced vs progressive branches
  - crop/offset alignment by subsampling
  - packed 10-bit (`v210`) bit packing/unpacking and tail handling
- Performance/behavior variability depends heavily on config combinations (`matrix/gamma/primaries/chroma` modes).

### Study Notes (for next chunk / deeper review)
- Continue at the truncated `transforms[]` table and `video_converter_lookup_fastpath()` implementation to understand fast-path eligibility logic fully.
- Verify how `async_tasks` safety is documented/enforced across callers.
- Trace how allocator ownership (`ConverterAlloc`, line-cache `pass_alloc/write_input`) prevents unnecessary copies and where writable guarantees are required.

### Chunk 2: `chunk-403d99b11eb8-00002-of-00002`

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-converter.c` (chunk `403d99b11eb8-00002-of-00002`)

### Purpose
This chunk is the tail of the fastpath conversion registry plus the fastpath selector and meta-transform helpers. It defines when `GstVideoConverter` can use specialized direct converters instead of generic conversion/scaling paths.

### Important symbols and configuration
- `transforms[]` (continued here): table-driven format-pair rules mapping `(in_format, out_format)` to capability flags and a `convert_*` function.
- Format coverage shown includes:
  - Planar YUV/gray/A420/YUV9/YVU9 permutations via `convert_scale_planes`.
  - Semi-planar NV12/NV16/NV24 family (and NV21/NV61 self-paths).
  - AYUV -> packed RGB(A) variants via `convert_AYUV_*`.
  - I420/YV12/A420 -> packed RGB(A) via `convert_I420_*`, `convert_A420_*`.
  - Same-format scaler paths for many RGB/YUV/16-bit formats.
- `video_converter_lookup_fastpath()`:
  - Rejects fastpath if dithering quantization is not `1`.
  - Rejects gamma-remap fastpath when size changes or transfer functions are not equivalent.
  - Computes conversion constraints: interlace, matrix/primaries equivalence, crop/border, alpha ops (`COPY/SET/MULT`).
  - Selects first matching `transforms[]` entry and installs `convert->convert`.
  - Allocates per-thread temporary lines: `guint16[(width + 8) * 4]`.
  - Calls `setup_scale()` if size not preserved; `setup_borderline()` if border needed.
- Public getters:
  - `gst_video_converter_get_in_info()` and `_get_out_info()` return internal `GstVideoInfo` pointers (`Since: 1.22`).
- `gst_video_converter_transform_metas()` (`Since: 1.28`):
  - Copies/transforms only video-related metas (tags whitelist).
  - Prefers matrix-based transform quark; falls back to scale quark only when no crop/border.
  - Requires writable destination buffer and positive output dimensions.

### Dependencies
- GStreamer video core types/macros: `GstVideoInfo`, `GstVideoFormat`, colorimetry helpers, interlace checks.
- GStreamer meta system: `GstMeta`, `transform_func`, meta API tag filtering, transform quarks.
- GLib utilities/memory: `g_new`, `g_malloc0`, `gboolean`, `g_return_val_if_fail`.

### Integration role
This logic is the dispatch gate between negotiated format/colorimetry settings and concrete conversion kernels. It directly affects performance, correctness of color/alpha handling, scaling setup, and metadata fidelity on converted buffers.

### Risks and caveats
- Fastpath eligibility is strict; unsupported combinations silently miss fastpath (`"no fastpath found"`), likely increasing CPU cost.
- Alignment checks use bitmask-style conditions (`(align & width/height) == 0`); misconfigured masks could disable valid paths.
- Temporary buffer allocation scales with thread count and width; memory pressure risk on high-resolution/many-thread runs.
- Meta fallback to scale transform is intentionally disabled when crop/border is active; some metas may not transfer in those cases.

### Study notes
- Cross-check the `transforms` struct definition in earlier file sections to map each boolean column precisely.
- Trace generic (non-fastpath) fallback path in chunk 1 to compare behavior/perf and validate parity for edge cases.
- Review cleanup/destructor logic for `convert->tmpline` ownership to confirm no leak on converter reconfiguration/destruction.
