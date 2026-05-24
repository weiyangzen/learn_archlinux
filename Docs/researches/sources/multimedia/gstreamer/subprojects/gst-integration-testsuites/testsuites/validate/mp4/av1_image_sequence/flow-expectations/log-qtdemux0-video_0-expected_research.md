# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/mp4/av1_image_sequence/flow-expectations/log-qtdemux0-video_0-expected

Source group: `group-024170-4348e64b2560`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/mp4/av1_image_sequence/flow-expectations/log-qtdemux0-video_0-expected`

### Purpose
Defines the expected `qtdemux` video pad output flow for an MP4 AV1 image-sequence validation test: event ordering, negotiated caps, timing segment, metadata tags, per-buffer checksums/timestamps/flags, and EOS.

### Important symbols / configuration captured
- Stream lifecycle events: `stream-start` → `caps` → `segment` → `tag`(stream/global) → buffers → `eos`.
- Caps snapshot:
  - `video/x-av1`
  - `alignment=tu`, `stream-format=obu-stream`
  - `codec_data=81200000`
  - `framerate=30/1`, `width=160`, `height=120`, `pixel-aspect-ratio=1/1`
  - `colorimetry=bt601`
- Segment: `TIME`, `start=0`, `stop=0:00:00.333333333` (10 frames at ~30 fps).
- Tags:
  - Stream: `video-codec=AV1`, bitrate fields, `container-specific-track-id=1`
  - Global: `container-format="ISO MP4/M4A"`, fixed `datetime=2026-02-02T12:29:45Z`
- Buffers:
  - 10 buffers, DTS=PTS increasing by ~33.333 ms
  - First buffer `flags=discont`, others `flags=delta-unit`
  - SHA1-like checksum per buffer used as golden content fingerprint.

### Dependencies
- GStreamer Validate flow-expectation matcher (consumes this textual golden log).
- `qtdemux` behavior and AV1-in-MP4 parsing/packetization outputs.
- Upstream asset determinism (bitstream and mux metadata must remain stable for checksum/tag matching).

### Integration role
Acts as a golden oracle in integration testsuite: confirms demuxed AV1 track semantics (caps/timing/metadata/content identity) for the `video_0` output of `qtdemux0` in the MP4 AV1 image-sequence scenario.

### Risks
- Brittle fields likely to drift:
  - `datetime` tag (if regenerated assets embed creation time).
  - Bitrate/tag recalculation differences across muxer/toolchain versions.
  - Buffer checksums break on any encoder/muxer/packetization change.
- Timing precision edge: mixed `0.033333333`/`0.033333334` durations may expose rounding-sensitive regressions.
- Assumes exact event order; benign upstream behavior changes can fail validation.

### Study notes
- Verify whether test harness compares full strict equality vs tolerances for tags/timing.
- Correlate `discont` + all-following `delta-unit` with expected AV1 image-sequence GOP semantics in this fixture.
- If failures appear, first diff: caps fields, datetime tag, and first mismatching checksum/timestamp line.

