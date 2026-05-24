# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/hls/with_empty_segments/flow-expectations/log-hlsdemux2-0-video_00-expected

Source group: `group-024162-5ff3502455c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/hls/with_empty_segments/flow-expectations/log-hlsdemux2-0-video_00-expected`

### Purpose
Golden expected flow log for the `hlsdemux2` video pad in the `with_empty_segments` validate scenario. It defines the exact event/buffer sequence the test harness should match.

### Important symbols / configuration
- Startup/control events:
  - `stream-start` with `GST_STREAM_FLAG_SELECT`, `group-id=1`
  - `stream-collection` named `adaptivedemux`
  - `segment` in `TIME`, starting at `0`
- Video caps are fixed and explicit:
  - `video/x-h264`, `stream-format=avc`, `alignment=au`
  - `3456x2160`, `profile=high`, `level=5.1`, `bt709`, `progressive`
  - `framerate=0/1` (unknown/unspecified nominal framerate)
- Gap signaling:
  - Initial run of `GstEventGap` from `0` to `~2.021666666s`
  - Second run of `GstEventGap` from `~4.021666666s` to `~6.026666666s`
  - Mostly `100ms` gaps plus tail gap (`21.666666ms`, `5ms`) to align timeline boundaries
- Buffers:
  - First media burst: `content-id 0..65` (`~2.02s` to `~4.02s`)
  - Second media burst: `content-id 66..135` (`~6.03s` to `~8.01s`)
  - First buffer has `discont` + `header`; most others are `delta-unit`; some are `marker` only
  - Ends with `event eos`

### Dependencies
- GStreamer validate flow-expectation matcher.
- HLS adaptive demux path (`hlsdemux2` / `adaptivedemux`) emitting `GstEventGap`.
- H.264 AU-aligned parser/demux output semantics (PTS/DTS reorder visible in log).

### Integration role
Acts as a regression contract for handling empty HLS segments: timeline must be preserved via gap events, then normal buffer flow resumes, then EOS. Any pipeline change affecting timestamping, gap coalescing, discontinuity flags, or caps can fail this test.

### Risks
- Highly brittle to nanosecond-level timestamp changes.
- Sensitive to scheduler/parser behavior (PTS/DTS ordering, AU durations).
- Gap chunking policy (`100ms` splitting + tail remainder) is implementation-specific; internal refactors may require expectation updates.
- `framerate=0/1` may hide assumptions in downstream components that expect fixed FPS.

### Study notes
- This file verifies “missing media is represented as timeline gaps, not dropped time.”
- Two distinct empty-segment windows are modeled (roughly `0–2.02s` and `4.02–6.03s`).
- Use this as the reference when debugging HLS discontinuity/gap handling regressions in `hlsdemux2`.

