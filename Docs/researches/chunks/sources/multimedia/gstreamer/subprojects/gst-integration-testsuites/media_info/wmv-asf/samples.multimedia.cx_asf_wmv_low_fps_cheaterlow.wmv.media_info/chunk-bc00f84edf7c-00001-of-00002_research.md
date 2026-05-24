## CHUNK Notes: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/wmv-asf/samples.multimedia.cx_asf_wmv_low_fps_cheaterlow.wmv.media_info` (bytes `0-262144`, partial)

### Purpose
This is a GStreamer media-info golden snapshot for an ASF/WMV sample (`...low_fps_cheaterlow.wmv`). It records expected stream caps, segment timing, per-frame timestamps, keyframe flags, and frame checksums for integration validation.

### Important symbols/configuration
- Root `<file>`:
  - `duration="107136000000"` (107.136s in ns), `frame-detection="1"`, `skip-parsers="0"`, `seekable="true"`.
  - Container caps: `video/x-ms-asf`.
- Audio stream `/001`:
  - Caps: `audio/x-wma`, `wmaversion=2`, `bitrate=64040`, `rate=44100`, `channels=2`, `depth=16`, `block_align=1487`.
  - Segment spans full file duration.
  - Most frame fields use sentinel `18446744073709551615` for unknown `duration/dts/offset`.
  - Tag reports codec string `WMA Version 8`.
- Video stream `/002`:
  - Caps: `video/x-wmv`, `wmvversion=1`, `width=360`, `height=240`, `format=WMV1`.
  - Segment also spans full duration.
  - Keyframes visible at least at IDs `0`, `56`, `202`, `352` (roughly 10s spacing in this chunk).
  - Mix of unknown frame durations and explicit `55000000` ns durations on some frames.
- This chunk ends mid-video-frame list (`id="438"` line truncated), so file is incomplete here.

### Dependencies
- Consumed by GStreamer integration/validation tooling that parses this XML schema (`file/streams/stream/segments/frame/tags`).
- Depends on deterministic checksum generation in the test pipeline for frame-level comparison.
- Tied to ASF demux + WMA/WMV parsing behavior and timestamp normalization in GStreamer.

### Integration role
- Acts as an oracle fixture for regression tests: expected caps negotiation, timeline continuity/discontinuity behavior, keyframe placement, and decoded-frame checksums.
- The sample name (`low_fps_cheaterlow`) and observed irregular PTS gaps suggest this fixture intentionally stresses timestamp/fps edge cases.

### Risks
- Sentinel max-uint64 values for timing/offset fields can be mishandled if code assumes finite timestamps.
- Irregular PTS spacing and jumps (notably early video frames) can trigger false regressions if timestamp policy changes.
- Large frame list is sensitive to tiny decode differences (codec/lib updates may alter checksums).
- Partial chunk view means conclusions about end-of-file behavior are incomplete until chunk 2 is reviewed.

### Study notes
- Confirm in chunk 2:
  - completion of video frame list and closing tags,
  - final timestamp alignment with file duration,
  - any additional keyframe cadence or discontinuity patterns.
- For debugging regressions, compare:
  - stream caps first,
  - segment boundaries,
  - then first divergence in `pts/is-keyframe/checksum` triplets.
