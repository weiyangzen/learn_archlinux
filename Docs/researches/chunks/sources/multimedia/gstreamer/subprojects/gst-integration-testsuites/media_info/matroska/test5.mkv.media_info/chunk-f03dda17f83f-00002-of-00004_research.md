### CHUNK Notes: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/matroska/test5.mkv.media_info` (`chunk-f03dda17f83f-00002-of-00004`)

- **Purpose**
  - This chunk is a long `<frame .../>` sequence from a `.media_info` fixture, likely used as a golden reference for integration tests.
  - It captures expected per-frame timing and content fingerprints for `test5.mkv`.

- **Important symbols/configuration seen**
  - Repeated attributes: `duration`, `id`, `is-keyframe`, `offset`, `offset-end`, `pts`, `dts`, `running-time`, `checksum`.
  - `dts="18446744073709551615"` appears throughout: this is the unsigned-64 max sentinel (commonly “unknown/none” in GStreamer-style timing fields).
  - `offset` / `offset-end` also use the same sentinel in this chunk, so byte offsets are intentionally unavailable/not asserted here.
  - `duration` is mostly `21333333` ns (~21.333 ms per frame, about **46.875 fps**), with occasional rounding-adjusted PTS steps.
  - `is-keyframe="true"` for all shown frames.
  - `running-time` mirrors `pts` in this chunk.
  - `checksum` changes each frame, acting as frame-content integrity anchors.

- **Dependencies**
  - Depends on tooling that emits this XML-like media report and computes frame checksums.
  - Consumed by test logic that compares actual demux/decode output against this expected frame timeline and checksum series.

- **Integration role**
  - Serves as regression oracle for Matroska handling in the integration testsuite.
  - Verifies stable behavior for timestamp propagation (`pts/running-time`), keyframe flags, and decoded frame content.

- **Risks / maintenance concerns**
  - Very brittle fixture: any codec, decoder, colorspace, or checksum-method change can invalidate many lines.
  - Sentinel-value semantics (`UINT64_MAX`) must be handled consistently; parser mistakes can treat “unknown” as real timestamps/offsets.
  - Large sequential data increases merge noise and makes manual review difficult.

- **Study notes**
  - Treat this as deterministic test data, not source logic.
  - For debugging failures, focus on first divergence in `id` + (`pts`, `duration`, `checksum`) rather than scanning entire chunk.
  - The periodic non-exact PTS spacing is expected from timescale rounding, not necessarily timing corruption.
