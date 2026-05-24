# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/mp4/qtdemux_ibpibp_non_frag_pull.default/flow-expectations/log-fakesink0-sink-expected

Source group: `group-024176-683f296ebc03`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/mp4/qtdemux_ibpibp_non_frag_pull.default/flow-expectations/log-fakesink0-sink-expected`

**Purpose**
- Golden expectation log for a GStreamer validate test (`qtdemux_ibpibp_non_frag_pull`) in MP4 pull-mode.
- Captures the exact sink-side segment event and buffer timing/flags that the test harness compares against runtime output.

**Important symbols / configuration**
- `event segment`: `format=TIME`, `start=0:00:00.333333333`, `stop=0:00:02.333333333`, `position=0:00:00.333333333`.
- Buffer fields used for validation: `dts`, `pts`, `dur`, `flags`.
- Flags observed:
  - `discont` on first buffer (stream discontinuity/start condition).
  - `delta-unit` on non-key/inter frames.
- Timestamp pattern shows decode-order vs presentation-order distinction (monotonic DTS, reordered PTS).

**Dependencies**
- Consumed by gst-validate integration test machinery (flow-expectation comparison).
- Semantically tied to `qtdemux` behavior, MP4 sample timing, and sink logging format (`fakesink` expectation output format).

**Integration role**
- Acts as a regression oracle: verifies demuxed output timing/order for an IBPIBP-style GOP in non-fragmented MP4 under pull scheduling.
- Ensures timestamp reordering and frame classification remain stable across changes.

**Risks / brittleness**
- Highly sensitive to tiny timestamp/rounding changes (`0:00:00.333333333` vs `...334`), so benign clock math changes can fail tests.
- Any change in logging format, flag emission policy, or demux timestamp normalization may invalidate expected lines.
- As a static expectation file, it can drift from actual intended behavior if codec/demux logic evolves without synchronized fixture updates.

**Study notes**
- The visible sequence demonstrates classic B-frame reordering: DTS increases steadily while PTS is not monotonic in decode order.
- Useful file for understanding how gst-validate encodes timing correctness as plain-text, line-by-line sink expectations.

