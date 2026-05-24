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

