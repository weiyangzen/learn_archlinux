## CHUNK Notes: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/matroska/test5.mkv.media_info` (partial)

### Purpose
- Golden-style media metadata/frame-dump for `test5.mkv` used by GStreamer integration tests.
- Captures expected stream caps, timing, keyframe layout, and per-frame checksums for regression detection.

### Important symbols/configuration seen
- Root `<file>`:
  - `duration="46665000000"` (~46.665s), `frame-detection="1"`, `skip-parsers="0"`, `seekable="true"`.
- Container/stream:
  - Container caps: `video/x-matroska`.
- Video stream (`id="/001:1258329745"`):
  - H.264 Main@L3.1, `stream-format=avc`, `alignment=au`, `1024x576`, `24/1 fps`, progressive, 8-bit 4:2:0.
  - `parsed=true`, `lcevc=false`.
  - Frame duration is consistently `41666665` ns (~24 fps).
  - Keyframes appear periodic (e.g., ids `0,24,48,...`).
  - PTS is not strictly monotonic by frame id (typical B-frame/reorder behavior).
  - `dts` is sentinel `18446744073709551615` (unknown/unset) for listed frames.
  - Per-frame `checksum` and byte `offset` are recorded.
  - Tag block includes `language-code=und`, `video-codec=H264`.
- Audio stream (`id="/002:3452711582"`, partial in this chunk):
  - AAC LC (`audio/mpeg`, `mpegversion=4`), stereo, 48kHz, `stream-format=raw`, `codec_data=1190`.
  - Frame duration `21333333` ns (AAC 1024-sample frames at 48kHz).
  - Audio frame `offset`/`offset-end` shown as sentinel max value in visible lines.

### Dependencies (inferred from metadata format/caps)
- Matroska demux path plus H.264/AAC parsing in GStreamer media-info tooling.
- Stable checksum/timestamp generation pipeline for deterministic test output.

### Integration role
- Acts as a fixture/expected output file in `gst-integration-testsuites/media_info/matroska`.
- Likely compared against generated media-info during CI to catch regressions in demux/parsing/timestamping/caps reporting.

### Risks
- Very brittle fixture: tiny parser/timestamp formatting changes can fail tests.
- Sentinel values (`dts` unknown, audio offsets unknown) can mask certain regression classes.
- Large repetitive frame list is hard to review manually and easy to corrupt.
- This is only chunk `1/4`; audio section is truncated mid-line, so full-file conclusions are limited.

### Study notes
- Verify invariants first: duration, caps, fps, keyframe cadence, checksum stability.
- Treat non-monotonic PTS-by-id in video as expected reorder behavior, not immediate failure.
- For failures, diff by categories: caps changes, timestamp changes, checksum changes, sentinel-field behavior.
