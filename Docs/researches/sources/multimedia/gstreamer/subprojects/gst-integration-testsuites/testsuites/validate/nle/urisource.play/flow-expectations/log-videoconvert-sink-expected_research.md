# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/nle/urisource.play/flow-expectations/log-videoconvert-sink-expected

Source group: `group-024189-77af1bcd50eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/nle/urisource.play/flow-expectations/log-videoconvert-sink-expected`

- **Purpose**
  - Golden `gst-validate` flow expectation for the `urisource.play` NLE test at the `videoconvert` sink.
  - Encodes the exact expected event/buffer timeline (including per-frame checksums) for regression comparison.

- **Important symbols / configuration captured**
  - Event order: `flush-start` → `flush-stop(reset-time=true)` → `stream-start(flags=GST_STREAM_FLAG_SELECT, group-id=2)` → `caps` → `segment` → buffers → `stream-group-done(group-id=2)` → `eos`.
  - Caps lock expected raw video format: `video/x-raw`, `I420`, `320x240`, `30/1`, progressive, PAR `1/1`, chroma-site `mpeg2`.
  - Segment defines a selected playback window: start `1.066s`, stop `2.066s`, `TIME` format, with `position=0.066s`, `duration=2.5s`.
  - Buffer stream is checksum-anchored (`sha1`-like hex), mostly `~33.333ms` frame durations, with first buffer flagged `discont`.

- **Dependencies**
  - Depends on GStreamer validate log parser/matcher semantics (event names, field values, order sensitivity).
  - Depends on deterministic decoded+converted frame content at `videoconvert` output (checksums are strict).

- **Integration role**
  - Acts as an oracle file in integration tests: actual sink flow must match this sequence and metadata for pass/fail.
  - Verifies seek/segment behavior, stream-group lifecycle handling, caps negotiation, and frame-accurate output identity.

- **Risks / fragility**
  - High brittleness: checksum expectations can break with codec/lib changes, colorspace conversion differences, SIMD/arch variance, or tiny rounding shifts.
  - Timestamp edge cases are visible here (`0.000333333` first duration, later `0.033000000` tail), so tolerance policy matters.
  - Duplicate initial PTS (`1.066s` appears twice) plus `discont` can be misunderstood if test readers assume monotonic unique PTS per buffer.

- **Study notes**
  - Use this file to learn expected sink-level behavior after flush+seek in NLE playback.
  - Compare with sibling flow-expectation logs in the same test suite to identify which invariants are strict across pipelines (event order/caps) vs content-specific (checksums).

