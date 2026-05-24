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
