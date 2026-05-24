# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/dash/seek_with_stop_between_fragments/flow-expectations/log-i-sink-expected

Source group: `group-024148-ad93ed9edf8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/dash/seek_with_stop_between_fragments/flow-expectations/log-i-sink-expected`

- **Purpose**: Golden sink-flow expectation for a DASH validate scenario (`seek_with_stop_between_fragments`). It defines the exact event/buffer sequence the test expects after a seek with a stop time.

- **Important symbols / configuration**:
  - `stream-start` with `GstEventStreamStart`, `group-id=1`, one video stream ID.
  - `caps` fixed to raw video: `video/x-raw`, `I420`, `928x446`, progressive, `framerate=0/1` (unknown/unspecified in caps).
  - Initial `segment` starts at `0`, then a `flush-start`/`flush-stop(reset-time=true)`, then a new `segment`:
    - `start=5.700s`, `stop=7.000s`, `time=5.700s`, `flags=0x01`.
  - Buffer markers:
    - First buffer at `0.014s` with `discont` before flush.
    - Post-seek first buffer (`content-id=1`) at `5.700s` with `discont`.
    - Final buffer at `6.977s`, then `eos`.

- **Dependencies**:
  - GStreamer event model (`GstEvent*`, segment/flush/eos semantics).
  - `GstVideoMeta` on buffers.
  - Adaptive demux pipeline context (`stream-collection ... adaptivedemux`) in DASH integration tests.

- **Integration role**:
  - Used by gst-validate flow comparison at sink level; asserts that seek+stop between fragment boundaries produces a flush/reset, a bounded post-seek segment, continuous decoded output, and clean EOS.

- **Risks / fragility**:
  - Timestamp-precise expectations can be brittle across demux/decoder timing changes.
  - Stream IDs and exact buffer cadence may vary with upstream pipeline behavior.
  - If seek/segment flag handling changes, this fixture may fail even when playback is functionally acceptable.

- **Study notes**:
  - This file validates **behavioral ordering** more than codec details: flush transition, discontinuity boundaries, segment window enforcement, and EOS after stop time.
  - Useful reference when debugging DASH seek regressions around fragment boundary handling.

