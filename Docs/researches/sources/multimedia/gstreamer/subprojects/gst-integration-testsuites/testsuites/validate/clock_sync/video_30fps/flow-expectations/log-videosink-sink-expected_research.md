# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/clock_sync/video_30fps/flow-expectations/log-videosink-sink-expected

Source group: `group-024146-c3992a411332`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/clock_sync/video_30fps/flow-expectations/log-videosink-sink-expected`

### Purpose
Golden expected sink-side flow log for the `clock_sync/video_30fps` validate scenario. It defines the exact event/buffer timeline a `videosink` path should produce during the test.

### Important symbols / configuration
- `stream-start` with `GST_STREAM_FLAG_NONE`, `group-id=1`.
- Two `caps` events:
  - `video/x-raw(memory:SystemMemory, meta:GstVideoOverlayComposition)`
  - `video/x-raw`
  - Shared format details: `I420`, `320x240`, `30/1`, progressive, PAR `1/1`.
- Initial `segment` starts at `0`.
- First buffer: `pts=0`, `dur=33.333333ms`, `flags=discont`, `meta=GstVideoMeta`.
- `flush-start` / `flush-stop(reset-time=true)` followed by a new `segment`:
  - `start=1s`, `stop=2s`, `time=1s`, `position=1s`, `flags=0x01`.
- Frame run from `1.000000000` to `1.966666666` at ~30fps, then `eos`.

### Dependencies
- GStreamer event model (`stream-start`, `caps`, `segment`, `flush-*`, `eos`).
- GStreamer video metadata/types (`GstVideoMeta`, overlay composition meta in caps).
- Validate flow-expectation comparison machinery (consumer of this expected log).

### Integration role
Acts as a strict oracle for integration tests: actual sink log output must match this sequence/timing pattern to confirm correct clock sync, segment/flush handling, caps negotiation behavior, and EOS termination.

### Risks / fragility
- Timestamp/duration precision is nanosecond-level and includes alternating `0.033333333`/`0.033333334`; small rounding differences can fail comparisons.
- Presence/order of dual caps events (with and without overlay meta) may vary across plugin/platform changes.
- Flush/segment semantics (`reset-time=true`, new segment at 1s) are sensitive to pipeline seek/clock behavior.

### Study notes
- Effective validated playback window is the post-flush segment `[1s, 2s)`, with ~30 frames.
- `discont` appears on first buffer of each segment phase, indicating discontinuity boundaries.
- This file is data-only (no executable logic), but encodes behavioral contracts for timing and event ordering.

