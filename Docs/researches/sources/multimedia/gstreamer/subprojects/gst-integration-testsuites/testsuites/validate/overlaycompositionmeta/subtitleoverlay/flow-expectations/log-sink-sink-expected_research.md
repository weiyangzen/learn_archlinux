# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/overlaycompositionmeta/subtitleoverlay/flow-expectations/log-sink-sink-expected

Source group: `group-024192-bc219cd68bf8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/overlaycompositionmeta/subtitleoverlay/flow-expectations/log-sink-sink-expected`

- **Purpose**
  - Golden flow log for a GStreamer validate test: expected downstream sink events/buffers when subtitle overlay composition metadata is propagated correctly.

- **Important symbols / configuration captured**
  - `caps`: `video/x-raw(memory:SystemMemory, meta:GstVideoOverlayComposition)` with `I420`, `320x240`, `30/1`, progressive.
  - Core event sequence: `stream-start` → `tag` (global + stream) → `segment(TIME, duration=3.5s)` → buffers → `eos`.
  - Buffer metadata expectations:
    - Always `GstVideoMeta`.
    - `GstVideoOverlayCompositionMeta` appears in timed windows (subtitle active periods).
    - First buffer also carries `GstVideoSEIUserDataUnregisteredMeta` and `discont`.
  - Tag payload includes Matroska container tags and H264/video/subtitle stream tags (including bitrate/statistics fields).

- **Dependencies**
  - GStreamer validate flow-check machinery and event/buffer log comparison.
  - Elements producing overlay composition meta (subtitle overlay path) and sink/meta introspection support.
  - Input media characteristics (Matroska + H264 + subtitle track) implicitly shape expected tags/timing.

- **Integration role**
  - Serves as strict expected output for regression testing of `overlaycompositionmeta/subtitleoverlay`.
  - Confirms both protocol-level correctness (events/tags/segment/EOS) and data-level correctness (meta presence on specific frames).

- **Risks / brittleness**
  - Highly sensitive to formatting/timing deltas (`0.033000000` vs `0.033333333` cadence details).
  - Tag fields like encoding description/bitrate/statistics can vary with muxer/decoder behavior.
  - Repeated duplicate lines indicate dual-observation in this test path; any monitor/topology change can break diffs.
  - Segment duration (`3.5s`) vs video frame content (~`3.333s`) means end-of-stream behavior is easy to regress.

- **Study notes**
  - Overlay meta appears in periodic bursts: roughly `0.0–0.467`, `0.967–1.467`, `1.967–2.467`, `2.967–3.300` with gaps between; this is the key behavioral signature to verify.
  - Mid-run tag normalization from `H264` to `"H.264 (Constrained Baseline Profile)"` is expected in this fixture.
  - If this test fails, first inspect:
    1. meta-on/meta-off frame ranges,
    2. duplicate-line structure,
    3. tag-string normalization differences.

