# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/h264/parse.trickmode_predicted.seek_trickmode_predicted/flow-expectations/log-parse-src-expected

Source group: `group-024157-e90dce15d983`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/h264/parse.trickmode_predicted.seek_trickmode_predicted/flow-expectations/log-parse-src-expected`

- **Purpose**: Golden `flow-expectations` log for a GStreamer validate test case covering H.264 parser behavior during **predicted-frame trickmode seek**. It defines the exact event/buffer sequence expected at parser source output.
- **Important symbols/configuration**:
  - Stream/caps contract: `video/x-h264`, `stream-format=avc`, `alignment=au`, `profile=high`, `level=2`, `320x240`, `30/1`, `parsed=true`, progressive 4:2:0 8-bit.
  - Segment timing starts at `0:00:00.066666666` and ends at `0:00:10.066666666`.
  - Mid-stream seek/reset pattern: `flush-start` -> `flush-stop reset-time=true` -> new `segment` (`flags=0x201`).
  - Buffers are mostly `delta-unit`; first buffer after each (re)start is `discont marker header` with `GstVideoSEIUserDataUnregisteredMeta`.
  - Repeated stream tags update `minimum-bitrate`/`maximum-bitrate` over time.
- **Dependencies**:
  - GStreamer core event model (`stream-start`, `caps`, `segment`, `tag`, `flush-*`, `eos`).
  - H.264 parser output semantics (DTS/PTS behavior, AU alignment, header/discontinuity flags).
  - `gst-validate` flow expectation matching infrastructure.
- **Integration role**:
  - Acts as assertion data for regression detection in trickmode seek pipelines.
  - Validates parser continuity recovery and timestamp/flag correctness across flush+segment restart.
- **Risks / fragility**:
  - Highly brittle to benign parser/tagging changes (bitrate tag evolution, timestamp rounding, metadata presence).
  - Tight coupling to exact event ordering and field values can fail across plugin/version variations.
- **Study notes**:
  - PTS often leads DTS, consistent with reordered H.264 output.
  - Compare pre-flush vs post-flush prefix: expected near-duplicate startup sequence confirms deterministic restart behavior.
  - Dynamic bitrate tag updates are part of expected behavior, not noise.

File reference: [log-parse-src-expected](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/h264/parse.trickmode_predicted.seek_trickmode_predicted/flow-expectations/log-parse-src-expected)

