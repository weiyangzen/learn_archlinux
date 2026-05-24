# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/mp4/qtdemux_tfdt_per_segment_not_per_fragment_push/flow-expectations/log-video-fakesink-sink-expected

Source group: `group-024181-e2c36967e721`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### File: [log-video-fakesink-sink-expected](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/mp4/qtdemux_tfdt_per_segment_not_per_fragment_push/flow-expectations/log-video-fakesink-sink-expected)

**Purpose**
- Golden expected sink-flow trace for a GStreamer validate test case targeting MP4 `qtdemux` behavior (`tfdt per segment, not per fragment`, push mode).
- Captures exact downstream event/buffer timeline to detect regressions in demux timestamp handling.

**Important Symbols / Configuration in the Log**
- `event segment`: `format=TIME`, `start=0:00:00.083416666`, `base=0`, `position=0:00:00.083416666`, `stop=none`.
- `buffer` fields used as assertions: `dts`, `pts`, `dur`, `flags`.
- Repeated `dur=0:00:00.041708333/334` implies ~23.976 fps cadence.
- Flags seen:
  - `discont` on first buffer (expected stream start discontinuity).
  - frequent `delta-unit` (non-keyframe samples).
  - intermittent `tag-memory` (memory-tagging detail propagated to sink).
- Terminal condition: `event eos`.

**Dependencies**
- Consumed by gst-validate/integration test machinery that compares actual fakesink logs against this expected file.
- Semantics depend on GStreamer core time/event model and `qtdemux` timestamp generation.

**Integration Role**
- Acts as a strict oracle for timestamp/order correctness at sink level, not just parser-level metadata.
- Verifies that segment/time mapping is stable across the full clip (~15.3s) and that EOS arrives after expected sample sequence.

**Risks / Fragility**
- High brittleness to tiny timestamp rounding changes (`...333` vs `...334`) across platforms/builds.
- `tag-memory` presence may vary with allocator/memory-path changes, potentially causing false failures.
- Any intentional change in frame reordering strategy (PTS vs DTS pattern) will require synchronized expectation updates.

**Study Notes**
- DTS is monotonic; PTS is reordered (expected for B-frame-like output ordering), so test is implicitly checking reorder correctness.
- Segment `start` equals first displayed PTS offset, consistent with non-zero composition start.
- Useful follow-up when debugging failures: compare where first divergence appears (`segment`, `dur` quantization, flag set, or EOS position).

