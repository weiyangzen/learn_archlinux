### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mxf/1080p_xavc_audio_conforming_accuracy.mxf.media_info` (chunk `00014/00016`)

- **Purpose**: This chunk is a long per-frame reference table (XML-style `<frame .../>` entries) for an MXF/XAVC test asset, used as deterministic ground truth for timing/order/content validation.
- **Important symbols/configuration**:
  - `id`: frame index (here roughly `758` to `1927`, chunk starts/ends mid-entry).
  - `duration="16683333"`: constant frame duration in ns (~59.94 fps, 60000/1001).
  - `is-keyframe`: periodic GOP markers; in this chunk keyframes appear every ~30 frames (`780, 810, 840, ...`).
  - `pts`, `dts`, `running-time`: timestamp model; `dts` is monotonic, `pts` shows reorder offsets (B-frame style presentation reordering).
  - `offset`: byte position in essence stream; larger jumps at keyframes indicate larger I-frames.
  - `offset-end="18446744073709551615"`: sentinel (`UINT64_MAX`) rather than real end offset.
  - `checksum`: 32-hex digest per frame (MD5-like), used for frame-accurate content verification.
- **Dependencies**:
  - Consumed by tooling/tests that can parse very large XML-like frame lists and 64-bit integer fields.
  - Coupled to GStreamer integration expectations for MXF demux/decode timestamp behavior and frame checksums.
- **Integration role**:
  - Acts as a golden baseline for regression tests around **audio/video conforming accuracy**: frame cadence, decode/presentation ordering, keyframe cadence, byte offsets, and frame identity.
- **Risks / gotchas**:
  - Naive checks expecting monotonic `pts` will fail; reorder-aware logic is required.
  - Converting ns timestamps to floating seconds can introduce rounding drift; keep integer-ns comparisons.
  - Sentinel `offset-end` can be misinterpreted as valid data.
  - Repeated checksums across distant frames are expected in this pattern-heavy clip; not automatically an error.
  - Chunk is partial (begins/ends mid-record), so no assumptions about file header/footer from this slice alone.
- **Study notes**:
  - Confirm GOP inference (30-frame keyframe interval) against adjacent chunks.
  - If debugging regressions, compare `(id, pts, dts, checksum)` tuples first; they capture timing + content integrity with minimal ambiguity.

