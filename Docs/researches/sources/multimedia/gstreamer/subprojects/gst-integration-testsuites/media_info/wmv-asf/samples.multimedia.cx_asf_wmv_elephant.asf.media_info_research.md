# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/wmv-asf/samples.multimedia.cx_asf_wmv_elephant.asf.media_info

Source group: `group-024135-08e7e23b6fcc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/wmv-asf/samples.multimedia.cx_asf_wmv_elephant.asf.media_info`

- **Purpose**: Golden media-info snapshot for an ASF/WMV sample (`...wmv_elephant.asf`) used by GStreamer integration tests to verify parsed stream metadata, timing, and decoded-frame checksums stay stable across changes.

- **Important symbols/configuration**:
  - Root `<file>`: `duration="27699000000"` (~27.699s), `frame-detection="1"`, `skip-parsers="0"`, `seekable="true"`.
  - Container stream caps: `video/x-ms-asf`.
  - Audio stream `/001`: `audio/x-wma`, `wmaversion=2` (WMA v8), `bitrate=128`, `rate=8000`, `channels=1`, with per-frame PTS/checksums and codec tag `"WMA Version 8"`.
  - Video stream `/002`: `video/x-msmpeg`, `msmpegversion=43` (Microsoft MPEG-4 v4.3), `160x120`, keyframe flags + per-frame PTS/checksums, codec tag `"Microsoft MPEG-4 4.3"`.
  - Many `duration/dts/offset` values are `18446744073709551615` (sentinel “unknown/none” style value), while PTS/running-time carry effective timing.

- **Dependencies**:
  - Relies on ASF demux + WMA + MSMPEG decode paths producing deterministic frame checksums.
  - Relies on media-info extractor emitting exact caps/tag formatting and segment metadata.

- **Integration role**:
  - Acts as expected-output fixture in `gst-integration-testsuites/media_info/...`.
  - Enables regression detection for parser/demux/decoder/timestamp behavior, not just “can play”.

- **Risks / fragility**:
  - Highly brittle to decoder implementation changes (checksum drift, keyframe placement shifts, timestamp rounding).
  - Sentinel-heavy fields can mask missing DTS/duration details unless tests explicitly validate PTS continuity.
  - Audio checksums are almost all identical (`f1d3...`, likely silence/near-constant content), so this sample is weaker for audio-content diversity coverage.

- **Study notes**:
  - Timeline appears nanosecond-based; verify expected duration math against segment `stop`.
  - Video includes irregular PTS gaps and mixed explicit frame durations near tail (`39ms`, `40ms`, `34ms`), useful for variable-timing edge cases.
  - Multiple keyframes (`id 0, 58, 91, 121`) make it useful for seek/keyframe regression checks.

