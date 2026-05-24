# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/validate/vtenc/vtenc_h265_b_frames/flow-expectations/log-enc-src-expected

Source group: `group-024695-20c18c4babdd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/validate/vtenc/vtenc_h265_b_frames/flow-expectations/log-enc-src-expected](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/validate/vtenc/vtenc_h265_b_frames/flow-expectations/log-enc-src-expected)

**Purpose**
- Golden `gst-validate` flow expectation for encoder source-pad output: event ordering, negotiated caps, timestamp behavior, buffer flags, and EOS.
- Validates B-frame reordering behavior via DTS/PTS differences.

**Important symbols / configuration captured**
- Event order: `stream-start` -> `caps` -> `segment` -> buffers -> `eos`.
- Caps currently show `video/x-h264` with `stream-format=avc`, `alignment=au`, `profile=main`, `level=1.3`, `320x240`, `25/1`.
- Segment uses `TIME` with large start/position offset (`1000:00:00.000000000`), typical in validate traces to make timestamp math explicit.
- Buffers:
  - First frame marked `discont`.
  - Following frames mostly `delta-unit`.
  - DTS and PTS are intentionally out of display order on some frames (reordering evidence).
- `meta=GstCoreMediaMeta` indicates Apple VideoToolbox/CoreMedia-backed buffer metadata.

**Dependencies**
- Consumed by GStreamer validate test harness flow-checking logic.
- Semantically tied to `vtenc` encoder behavior and timestamp/flag generation.
- Indirectly depends on platform encoder stack (CoreMedia/VideoToolbox), as reflected by metadata.

**Integration role**
- Acts as regression oracle for the encoder-output stream contract.
- Ensures downstream changes in encoder plugin, caps negotiation, or timestamp handling do not silently alter expected flow semantics.

**Risks / anomalies**
- Directory name suggests H.265 (`vtenc_h265_b_frames`) while caps declare `video/x-h264`; this may be intentional test fixture reuse or a naming/content drift risk.
- `codec_data` and exact caps are brittle across encoder/profile/platform updates, potentially causing noisy test failures.
- Timestamp pattern validates specific reordering behavior; encoder policy changes (B-frame depth/strategy) can break expectation even if output remains valid.

**Study notes**
- Interpret this file as a strict textual contract, not just “sample output.”
- For debugging failures, compare in order: caps diff, segment fields, then per-buffer DTS/PTS/flags.
- Reordering is confirmed where decode order (`dts`) and display order (`pts`) diverge on intermediate frames.

