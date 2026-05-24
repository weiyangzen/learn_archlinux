# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/validate/opencv/cvtracker/flow-expectations/log-tracker-src-expected

Source group: `group-024683-c8339878f0a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/validate/opencv/cvtracker/flow-expectations/log-tracker-src-expected`

**Purpose**
- Golden/expected `gst-validate` flow log for the OpenCV `cvtracker` test path.
- Defines the exact event + buffer metadata sequence that the tracker source output should produce.

**Important symbols / configuration captured**
- Stream lifecycle: `stream-start` (group-id `1`) -> `caps` -> `segment` -> many `buffer` entries -> `eos`.
- Fixed media caps: `video/x-raw`, `RGB`, `320x240`, `30/1`, progressive, mono.
- Buffer timing: starts at `pts=0`, ~`33.333ms` per frame (30 fps), runs to ~`2.966s`.
- Metadata expectations:
  - First frame: `flags=discont`, only `GstVideoMeta`.
  - Subsequent frames: `GstVideoMeta` + `GstVideoRegionOfInterestMeta[x,y,width,height]`.
- ROI box is ~`49-50` px (occasionally 48/51), with coordinates moving frame-to-frame (trajectory check).

**Dependencies implied**
- GStreamer core event/buffer semantics (`stream-start`, `segment`, timestamps, EOS).
- Video metadata types: `GstVideoMeta`, `GstVideoRegionOfInterestMeta`.
- OpenCV tracker behavior in `gst-plugins-bad` test pipeline (producer of ROI updates).

**Integration role**
- Serves as a deterministic oracle for validation tests: compares real run output against this expected log.
- Verifies both transport correctness (events/timing/caps) and computer-vision integration correctness (ROI emission and motion continuity).

**Risks / fragility**
- High brittleness to algorithm/version changes: small tracker output drift can fail tests.
- Timing/string formatting sensitivity (`dur` alternates in nanosecond rounding).
- Resolution/framerate/caps are hard-coded; pipeline changes require fixture updates.
- First-buffer special case (`discont`, no ROI) is easy to regress if startup behavior changes.

**Study notes**
- Treat this as behavioral contract, not source code.
- For failures, diff in this order: event sequence -> caps/segment -> frame timestamps -> ROI path/size.
- ROI path appears smooth and continuous, useful for spotting dropped/reordered frames or tracker instability.

