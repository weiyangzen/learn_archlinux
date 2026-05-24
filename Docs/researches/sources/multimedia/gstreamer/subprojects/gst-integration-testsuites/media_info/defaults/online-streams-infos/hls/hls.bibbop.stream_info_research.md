# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/defaults/online-streams-infos/hls/hls.bibbop.stream_info

Source group: `group-024118-770836db1e41`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/defaults/online-streams-infos/hls/hls.bibbop.stream_info`

**Purpose**
- Static reference fixture describing expected media-info extraction for an HLS playlist (`bipbopall.m3u8`).
- Used to validate that pipeline/discovery reports stable container-level and stream-level metadata for an online HLS source.

**Important symbols / configuration**
- Root `<file ...>` attributes:
  - `duration="60000000000"` (nanoseconds-style value; ~60s expectation).
  - `uri="http://127.0.0.1:8079/defaults/bipbop/bipbopall.m3u8"` (local test server endpoint).
  - `seekable="true"`, `frame-detection="0"`, `skip-parsers="0"`.
- Container caps:
  - `<streams caps="application/x-hls">`.
- Audio stream expectations:
  - `type="audio"`, AAC in ADTS (`audio/mpeg`, `mpegversion=4`, `profile=lc`, `rate=22050`, `channels=1`).
  - Tag includes `audio-codec="MPEG-4 AAC"`.
- Video stream expectations:
  - `type="video"`, H.264 AVC (`video/x-h264`, `stream-format=avc`, `parsed=true`, `alignment=au`).
  - Low-res baseline profile (`192x144`, `profile=constrained-baseline`, `level=1.1`).
  - Tag includes `video-codec=H.264`.
- File-level tags combine both codec labels.

**Dependencies**
- Depends on a reachable local HTTP fixture server at `127.0.0.1:8079`.
- Depends on GStreamer HLS demux/discovery behavior and codec parser reporting format (caps/tag strings).
- Implicit dependency on exact caps serialization conventions used by the test harness.

**Integration role**
- Acts as a golden-output artifact in integration tests under `gst-integration-testsuites/media_info/defaults/online-streams-infos/hls`.
- Confirms end-to-end metadata extraction for online HLS content, including codec tags and key caps fields.

**Risks**
- Brittle to harmless upstream metadata formatting changes (caps field order/extra fields/tag wording).
- Localhost port/path coupling can fail if fixture server config changes.
- `framerate=(fraction)0/1` may mask uncertainty in detected frame rate; behavior changes could trigger diffs.
- Empty `<segments>` blocks suggest segment-level assertions are intentionally absent; regressions there may go unnoticed.

**Study notes**
- Treat this file as a canonical expectation snapshot, not source logic.
- When failures occur, compare:
  1. URI availability/fixture serving.
  2. Caps normalization/serialization differences.
  3. Tag string escaping (`&quot;MPEG-4\ AAC&quot;`) and parser output drift.

