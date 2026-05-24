# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/mp4/qtdemux_tfdt_per_segment_not_per_fragment_pull/flow-expectations/log-video-fakesink-sink-expected

Source group: `group-024180-e7b7b0c819c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/mp4/qtdemux_tfdt_per_segment_not_per_fragment_pull/flow-expectations/log-video-fakesink-sink-expected`

- **Purpose**
  - Golden “expected sink flow” log for a GStreamer validate integration test.
  - Encodes the expected timestamp/flag behavior for MP4 demuxing in the `qtdemux_tfdt_per_segment_not_per_fragment_pull` scenario, ending with `eos`.

- **Important symbols / configuration in this file**
  - `event segment`: `format=TIME` with non-zero `start=0:00:00.083416666`; this anchors output timeline.
  - `buffer` fields:
    - `dts` is monotonic and steps by ~`0:00:00.041708333` (frame cadence, ~23.976 fps).
    - `pts` is reordered relative to `dts` (not strictly increasing line-to-line), showing presentation reordering.
    - `dur` is near-constant (~41.708333 ms).
    - `flags`: first buffer `discont`; most others `delta-unit`; periodic buffers without `delta-unit` likely random-access/key access points.
  - `event eos` marks expected normal termination.

- **Dependencies**
  - GStreamer validate flow-expectation comparison logic (string-level/log-level matching).
  - `qtdemux` timestamp generation behavior for MP4 with `tfdt`.
  - Upstream test pipeline element logging format (`fakesink` sink log schema).

- **Integration role**
  - Acts as the regression oracle for this specific validate test case.
  - Confirms that pull-mode demux output timing/flags remain stable when interpreting `tfdt` in this test’s segment-vs-fragment condition.

- **Risks / fragility**
  - Extremely brittle to tiny timestamp/rounding differences (single-ns or formatting drift can fail test).
  - Large static fixture is hard to audit manually.
  - Any intended codec/container timestamping update can require full fixture regeneration.

- **Study notes**
  - Read this as a decode-order (`dts`) vs presentation-order (`pts`) reference, not as strictly monotonic presentation lines.
  - Segment start offset (`83.416666 ms`) plus stable frame duration are the key invariants to verify first.
  - For debugging failures, compare: first segment event, first `discont` buffer, cadence consistency, periodic non-`delta-unit` buffers, and final `eos`.

