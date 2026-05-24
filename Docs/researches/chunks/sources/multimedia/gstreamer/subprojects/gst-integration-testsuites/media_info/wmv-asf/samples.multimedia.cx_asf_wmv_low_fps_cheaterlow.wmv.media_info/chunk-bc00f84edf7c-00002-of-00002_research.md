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
