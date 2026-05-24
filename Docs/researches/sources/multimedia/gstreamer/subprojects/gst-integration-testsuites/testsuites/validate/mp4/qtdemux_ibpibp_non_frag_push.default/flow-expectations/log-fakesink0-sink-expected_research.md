# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/mp4/qtdemux_ibpibp_non_frag_push.default/flow-expectations/log-fakesink0-sink-expected

Source group: `group-024177-0cb7e2569eee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/mp4/qtdemux_ibpibp_non_frag_push.default/flow-expectations/log-fakesink0-sink-expected`

**Purpose**
- Golden expected sink log for a GStreamer validate test (`qtdemux_ibpibp_non_frag_push`), used to assert demuxed MP4 output timing/order in push mode.

**Important symbols / configuration**
- `event segment` (`format=TIME`) defines playback window: start `0:00:00.333333333`, stop `0:00:02.333333333`.
- `buffer` fields under test: `dts`, `pts`, `dur`, `flags`.
- Flags of interest:
  - `discont` on first buffer (new/discontinuous stream start at sink).
  - `delta-unit` on predicted/non-key samples.
  - Non-`delta-unit` entries likely keyframes (I-frames).
  - `tag-memory` appears on all buffers (memory tagging detail expected by validator).
- Terminal `event eos` confirms clean stream end.

**Dependencies**
- Consumed by gst-validate integration harness and fakesink log comparator.
- Implicitly depends on stable qtdemux timestamp/flag behavior and exact log formatting.

**Integration role**
- Regression oracle for decode/display reordering behavior (IBP-style GOP): DTS increases monotonically, while PTS is reordered (`...1.000...` before `...0.666...`, etc.).
- Verifies segment clipping/start offset plus end-of-stream signaling.

**Risks**
- Brittle against harmless implementation changes (timestamp rounding, flag naming/order, memory-tag behavior).
- Small duration precision differences (`0.333333333` vs `0.333333334`) can trigger false failures.
- If demuxer/validator logging format changes, this fixture may fail without functional regression.

**Study notes**
- When failures occur, first classify: real ordering regression vs formatting/rounding drift.
- Check DTS monotonicity, PTS display order, keyframe/delta flags, and segment bounds before updating expected output.
- Compare against sibling MP4 validate cases to confirm intended GOP/timestamp semantics.

