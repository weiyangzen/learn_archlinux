# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/overlaycompositionmeta/playsink/flow-expectations/log-sink-sink-expected

Source group: `group-024191-27f8d476b618`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/overlaycompositionmeta/playsink/flow-expectations/log-sink-sink-expected`

**Purpose**
- Golden expected sink-log for a `gst-validate` integration test around `playsink` + `GstVideoOverlayCompositionMeta`.
- Encodes the exact event/buffer flow the test asserts (ordering, metadata presence, EOS).

**Important symbols / configuration captured**
- Stream setup events: `stream-start`, `tag`, `caps`, `segment`, then buffers, then `eos`.
- Caps require overlay-capable raw video:  
  `video/x-raw(memory:SystemMemory, meta:GstVideoOverlayComposition), format=I420, 320x240, 30/1`.
- Buffer metadata of interest:
  - Always: `GstVideoMeta`
  - First frame also has: `GstVideoSEIUserDataUnregisteredMeta`, `flags=discont`
  - Overlay phases include: `GstVideoOverlayCompositionMeta`
- Tag evolution is part of expected behavior:
  - Container tags (`Matroska`, datetime)
  - Stream tags (codec string changes from `H264` to `H.264 (Constrained Baseline Profile)`)
  - Later bitrate enrichment (`minimum-bitrate`, `maximum-bitrate`).

**Dependencies**
- GStreamer validate/log comparison infrastructure.
- `playsink` pipeline behavior, Matroska/x264-tagged source characteristics.
- Stable serializer formatting for tags/caps/events in validate logs.

**Integration role**
- Acts as the oracle for pass/fail in this test case: runtime sink log must match this flow expectation.
- Verifies not just decode/playback, but correct propagation and temporal presence/absence of overlay composition metadata.

**Risks / brittleness**
- Highly strict text matching can fail on benign changes:
  - Tag formatting/ordering differences
  - Codec string normalization changes
  - Metadata emission timing shifts
  - Tool/version-specific tag content (e.g., mkvmerge stats fields, datetime).
- Repeated duplicate lines indicate this expectation assumes mirrored dual logging paths; topology changes could invalidate it.

**Study notes**
- Overlay meta appears in periodic windows (present, then absent, then present), suggesting intentional time-scoped overlays.
- Frame cadence is ~33.333ms (30 fps), with PTS quantized as `...033000000`/`...067000000` etc.
- Useful checkpoints when debugging:
  1. `caps` includes `meta:GstVideoOverlayComposition`.
  2. First buffer carries `discont` and SEI user-data meta.
  3. Overlay meta toggles at expected PTS ranges.
  4. `eos` occurs after final overlay-bearing frames near 3.3s.

