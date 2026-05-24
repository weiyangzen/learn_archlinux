# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/scenarios/backward_playback_with_start/flow-expectations/log-videosink-sink-expected

Source group: `group-024104-f3dc4fda4a28`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/scenarios/backward_playback_with_start/flow-expectations/log-videosink-sink-expected`

**Purpose**
- Golden expected sink log for a GES integration scenario validating backward playback behavior with seeks/flushes.
- Defines exact event/buffer sequence the test harness should observe on the video sink.

**Important symbols / configuration**
- `stream-start`, `caps`, initial forward `segment` (`stop=1.0s`) then multiple reverse `segment` events (`rate=-1.0`).
- Video caps lock expected format: `video/x-raw`, `I420`, `1280x720`, `30/1`, progressive.
- Buffer-level invariants:
  - PTS steps of ~`33.333ms` (30 fps), descending in reverse segments.
  - First buffer after each new segment has `flags=discont`.
  - Metadata expected on each frame: `GstVideoMeta`, `GESFrameCompositionMeta`.
- Content identity via `checksum`:
  - Long runs with `3568d6...` then later run with `f4ac50...` indicate expected visual-content change across timeline region.

**Dependencies**
- GStreamer event semantics (`flush-start/stop`, `segment`, `eos`).
- GES composition metadata emission (`GESFrameCompositionMeta`).
- Integration-test comparator that diffs actual sink logs against this file.

**Integration role**
- Serves as the assertion artifact for `backward_playback_with_start`; verifies reverse playback ordering, segment boundaries, discontinuities, and EOS handling after repeated flush/seek cycles.

**Risks / fragility**
- Highly brittle to timing/caps changes (fps, rounding like `0.033333333` vs `0.033333334`).
- Checksum-based expectations will fail if rendering/composition changes even when behavior is logically acceptable.
- Repeated flush/segment/EOS blocks may mask regressions if test intent (loop vs repeated seek) is not documented elsewhere.

**Study notes**
- Read log in blocks: `flush-stop -> segment(rate=-1) -> descending buffers -> eos`.
- Distinguish timeline windows by `segment stop/position/time` and checksum transitions.
- Key correctness signal is monotonic descending PTS within each reverse segment plus `discont` at segment starts.

