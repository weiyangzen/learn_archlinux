# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/overlaycompositionmeta/textoverlay/flow-expectations/log-sink-sink-expected

Source group: `group-024193-07b83e973523`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/overlaycompositionmeta/textoverlay/flow-expectations/log-sink-sink-expected`

- **Purpose**
  - Golden “expected sink log” for a `gst-validate` flow test in the `overlaycompositionmeta/textoverlay` suite.
  - Encodes the exact event/buffer sequence that should reach the sink, including when `GstVideoOverlayCompositionMeta` is present vs absent.

- **Important symbols / configuration captured**
  - `stream-start` with `GST_STREAM_FLAG_SELECT`, `group-id=1`.
  - `caps`: `video/x-raw(memory:SystemMemory, meta:GstVideoOverlayComposition)`, `I420`, `320x240`, `30/1`, `bt601`, progressive.
  - `segment`: `TIME`, total duration `0:00:03.500000000`.
  - Tag payloads show Matroska container and H.264/x264 stream metadata (including later refined codec string: `H.264 (Constrained Baseline Profile)`).
  - Buffers include `GstVideoMeta` always; `GstVideoOverlayCompositionMeta` appears in alternating time windows; first frame also has `GstVideoSEIUserDataUnregisteredMeta`.
  - All events/buffers appear as duplicated consecutive lines (test expects that exact duplication pattern).

- **Dependencies (observable from fixture content)**
  - GStreamer core event/tag/caps machinery.
  - Video metadata types: `GstVideoMeta`, `GstVideoOverlayCompositionMeta`, `GstVideoSEIUserDataUnregisteredMeta`.
  - Upstream media characteristics indicate Matroska + H.264 test media source.

- **Integration role**
  - Serves as a strict regression oracle for sink-side behavior in integration tests.
  - Verifies both pipeline timeline integrity (PTS/duration/order/EOS) and overlay metadata propagation behavior across frames.

- **Risks / brittleness**
  - Highly order- and timestamp-sensitive; tiny scheduling/rounding changes can fail this fixture.
  - Duplicated-line expectation is fragile if logging topology or sink instrumentation changes.
  - Tag-string differences across plugin/container parser versions (e.g., codec naming/detail fields) can create false negatives.
  - Embedded muxer/statistics strings/date fields make regenerated assets likely to require fixture updates.

- **Study notes**
  - Overlay metadata presence appears periodic: present for roughly ~0.5s blocks, absent for ~0.5s blocks, then present again (repeating), consistent with time-gated text overlay/subtitle activity.
  - Useful follow-up is to compare with the companion scenario definition to map these windows to intended cue timings.

