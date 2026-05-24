# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/wmv-asf/samples.multimedia.cx_asf_wmv_low_fps_cheaterlow.wmv.media_info

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/wmv-asf/samples.multimedia.cx_asf_wmv_low_fps_cheaterlow.wmv.media_info`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/wmv-asf/samples.multimedia.cx_asf_wmv_low_fps_cheaterlow.wmv.media_info/chunk-bc00f84edf7c-00001-of-00002_research.md` |
| 2 | 262144-503578 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/wmv-asf/samples.multimedia.cx_asf_wmv_low_fps_cheaterlow.wmv.media_info/chunk-bc00f84edf7c-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-bc00f84edf7c-00001-of-00002`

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

### Chunk 2: `chunk-bc00f84edf7c-00002-of-00002`

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/wmv-asf/samples.multimedia.cx_asf_wmv_low_fps_cheaterlow.wmv.media_info` (CHUNK 2/2)

- **Purpose**: This chunk is the tail of a MediaInfo-style XML baseline used by GStreamer integration tests. It enumerates decoded video frames (IDs ~439–1378 here) with timestamps and per-frame checksums, then closes with stream/container codec tags.
- **Important symbols/configuration**:
  - Repeated `<frame .../>` records with fields: `id`, `is-keyframe`, `pts`, `running-time`, `duration`, `checksum`.
  - Frequent sentinel value `18446744073709551615` in `duration`, `offset`, `offset-end`, `dts` (effectively “unknown/none” in unsigned 64-bit form).
  - Non-sentinel frame duration appears often as `55000000` ns (55 ms), indicating low-fps cadence in parts of the stream.
  - End tags confirm codecs/container: `container-format=ASF`, `video-codec="Microsoft Windows Media 7"`, `audio-codec="WMA Version 8"`, `bitrate=64040`.
- **Dependencies**: Relies on the test harness/parser that consumes this XML schema plus codec-capable decode paths for ASF + WMV7 + WMA8 to reproduce frame checksums/timing.
- **Integration role**: Serves as a golden reference artifact for regression checks (demux/decode/timestamp behavior), especially for tricky low-fps WMV timing/keyframe behavior.
- **Risks**:
  - Many unknown/sentinel timing fields can mask certain timing regressions.
  - Checksum baselines can be brittle across decoder/backend changes (platform or codec implementation differences).
  - Noticeable PTS discontinuities/gaps in this chunk (e.g., around frame IDs ~504, ~1089, ~1369) mean tests must distinguish expected sparse cadence from real timestamp bugs.
  - Keyframe bursts (e.g., clusters near IDs ~698–700, ~1047–1053, ~1328–1339) may stress seeking/GOP assumptions.
- **Study notes**:
  - Use this chunk to study long-run timestamp monotonicity and cadence shifts, not stream header semantics (those are mostly earlier in file).
  - Correlate sentinel-heavy timing with parser logic to ensure `NONE`/unknown values are handled intentionally.
  - If debugging failures, compare first mismatch by `frame id + checksum + pts` rather than checksum alone.
