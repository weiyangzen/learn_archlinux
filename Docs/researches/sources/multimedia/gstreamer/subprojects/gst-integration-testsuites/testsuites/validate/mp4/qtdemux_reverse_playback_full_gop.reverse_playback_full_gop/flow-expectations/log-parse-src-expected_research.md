# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/mp4/qtdemux_reverse_playback_full_gop.reverse_playback_full_gop/flow-expectations/log-parse-src-expected

Source group: `group-024178-e21a8e4e5eb9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/mp4/qtdemux_reverse_playback_full_gop.reverse_playback_full_gop/flow-expectations/log-parse-src-expected`

**Purpose**
- Golden expected-event trace for the parser source (`log-parse-src`) in a `qtdemux` reverse-playback validation test.
- Defines exact event/buffer ordering that `gst-validate` should match for “reverse playback with full GOP” behavior on MP4/H.264.

**Important symbols / configuration captured**
- Stream setup:
  - `stream-start` with `group-id=1`.
  - H.264 caps: `video/x-h264`, `stream-format=avc`, `alignment=au`, `profile=high`, `level=2`, `320x240`, `30/1`, progressive.
- Segmenting and seek behavior:
  - Initial forward segment (`rate` implicit +1) from `start=0:00:00.066666666` to `stop=0:00:10.066666666`.
  - Reverse-playback transition via `flush-start` / `flush-stop reset-time=true`.
  - New segment with `rate=-1.0`, `start=0:00:05.066666666`, `time=0:00:05.000000000`, `stop=0:00:10.066666666`.
- Metadata/tag evolution:
  - Global tags (encoder/container/timestamp/description).
  - Repeated stream tags with changing `minimum-bitrate` / `maximum-bitrate` values during playback.
- Buffer-level expectations:
  - First AU after discontinuity marked `flags=discont marker header` with `GstVideoSEIUserDataUnregisteredMeta`.
  - Long AU sequence with `dur≈33.333ms`; DTS increments regularly while PTS shows reordering (B-frame style).
  - Final `event eos`.

**Dependencies**
- Depends on GStreamer validate log-matching semantics and stable event serialization.
- Functionally tied to:
  - `qtdemux` (MP4 demux/seek/reverse handling),
  - H.264 parsing/caps negotiation,
  - tag emission behavior from demux/parser path.

**Integration role**
- Acts as regression oracle in integration testsuites: if runtime output diverges (event order, caps, segment fields, tags, buffer flags/timestamps), reverse-playback behavior is considered regressed.
- Especially important for trick-play + GOP-boundary correctness across demux/parser boundary.

**Risks / fragility**
- High brittleness to benign runtime differences:
  - tag update cadence/values,
  - tiny timestamp rounding differences,
  - metadata presence/order changes.
- Reverse-seek expectations are strict; implementation improvements in demux/parser may require expectation refresh even if behavior is acceptable.
- Large trace size increases maintenance cost and review difficulty.

**Study notes**
- Focus review checkpoints on:
  1. `flush-start`/`flush-stop` then negative-rate segment correctness.
  2. Discontinuity/header AU after seek.
  3. DTS monotonicity vs PTS reordering pattern.
  4. EOS arrival after expected buffer run.
- For future diffs, classify mismatches by class first: control events, segment math, tags, or timestamp topology.

