## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mxf/1080p_xavc_audio_conforming_accuracy.mxf.media_info` (chunk `00015/00016`)

### Purpose
This chunk is a frame-level reference segment for a GStreamer integration test asset (`1080p_xavc_audio_conforming_accuracy.mxf`). It records expected per-frame decode/timing/checksum data plus embedded MXF structural metadata, used as a golden baseline for conformance/regression checks.

### Important symbols and configuration
- Repeated `<frame .../>` entries with key attributes:
  - `id`, `duration`, `is-keyframe`, `offset`, `pts`, `dts`, `running-time`, `checksum`.
- `duration="16683333"` ns throughout almost all shown frames, matching ~`60000/1001` frame rate cadence.
- `offset-end="18446744073709551615"` appears as a sentinel (`UINT64_MAX` style value).
- `pts`/`dts` pattern shows reorder behavior (decode order vs presentation order), expected for inter-frame coded video.
- `is-keyframe="true"` appears periodically (roughly GOP boundaries in this region).
- `checksum` changes per frame and is the core oracle for decoded-frame correctness.
- `<tags><tag content="...mxf-structure=...">` contains escaped MXF metadata:
  - `preface`, `identifications`, `content-storage`, `material-package`, `timeline-track`, `sequence`, `source-clip`, etc.
  - Visible identification fields include Adobe Premiere Pro (`version-string 14.0.3`), toolkit `5.1.3.0.1`, platform `win32`, modification timestamp `2020-09-29 16:42:41.078`.
  - Timecode/track fields show `edit-rate=60000/1001`, `drop-frame=true`, and `duration=3012`.

### Dependencies
- Depends on the `.media_info` schema consumed by GStreamer validate tooling (frame-by-frame expected-results comparisons).
- Depends on stable decoder output characteristics (same decoded frame bytes -> same checksums).
- Depends on MXF structure parsing/serialization compatibility for the escaped `mxf-structure` blob.

### Integration role
- Acts as a golden reference slice for long-run validation of MXF demux/decode/timestamp correctness.
- This chunk covers late-middle timeline data (`frame id` ~1928 to ~3011 in this slice), helping detect drift/regressions that only appear after sustained playback.

### Risks
- Chunk boundaries cut content mid-structure (start and end are partial), so this slice alone is not parse-complete XML.
- Escaped nested metadata is brittle: small escaping/format changes can fail strict comparison despite semantically equivalent metadata.
- Checksums are high-signal but can become noisy across platform/codec path changes if the test harness is not tightly normalized.

### Study notes
- Verify full-file continuity with adjacent chunks before drawing conclusions about global structure validity.
- For debugging timestamp bugs, focus on `pts/dts/running-time` deltas around keyframes and reorder points.
- For content identity checks, use `checksum` + `id` pairs first; use `mxf-structure` fields for provenance/packaging validation.
