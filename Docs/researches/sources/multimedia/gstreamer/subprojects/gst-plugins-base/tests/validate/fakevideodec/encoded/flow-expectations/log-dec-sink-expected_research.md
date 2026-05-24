# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/fakevideodec/encoded/flow-expectations/log-dec-sink-expected

Source group: `group-024890-9183d0217d56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/fakevideodec/encoded/flow-expectations/log-dec-sink-expected`

- **Purpose**: Golden expectation log for the decoder **sink pad** in a validate test. It defines the exact incoming encoded stream event/buffer sequence the test harness should observe.
- **Important symbols/configuration**:
  - `event caps: video/x-h264` with `parsed=true`, `640x480`, `framerate=20/1`.
  - `event segment: format=TIME`, start/base/position all zero, `stop=none`.
  - 20 buffers, `pts` from `0.000` to `0.950` in `0.050s` steps (matches 20 fps timing).
  - First buffer has `flags=discont` (expected stream discontinuity at start).
  - `content-id` uses even numbers `0..38`.
  - Terminal `event eos`.
- **Dependencies**: GStreamer validate logging format and fakevideodec test harness that compares runtime logs to this static expectation.
- **Integration role**: Acts as a regression oracle for decoder input behavior (caps negotiation + segment + timestamp progression + EOS ordering).
- **Risks / fragility**:
  - Highly strict textual matching; harmless upstream formatting/caps field ordering changes can fail tests.
  - Timestamp precision assumptions (nanosecond formatting) may break across log-format changes.
  - Buffer `dur=1.000s` while PTS increments by `0.050s` is unusual; if semantics change, test intent can become unclear.
- **Study notes**:
  - Even `content-id` pattern pairs with odd IDs on decoder output expectation, useful for tracing 1:1 transform behavior.
  - Check this file together with `log-dec-src-expected` to validate sink→src mapping and metadata addition.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/fakevideodec/encoded/flow-expectations/log-dec-src-expected`

- **Purpose**: Golden expectation log for the decoder **source pad** output after fake decoding.
- **Important symbols/configuration**:
  - `event caps: video/x-raw` with `format=RGBA`, `640x480`, `framerate=20/1`, `pixel-aspect-ratio=1/1`, `interlace-mode=progressive`, plus multiview/colorimetry fields.
  - Same TIME segment baseline as sink expectation.
  - 20 buffers, `pts` progression identical to sink (`0.000`..`0.950` every `0.050s`).
  - First buffer `flags=discont`.
  - Every buffer carries `meta=GstVideoMeta` (key post-decode expectation).
  - `content-id` uses odd numbers `1..39`.
  - Ends with `event eos`.
- **Dependencies**: Raw video caps definitions from GStreamer video types, validate log comparison machinery, and fakevideodec behavior for metadata attachment.
- **Integration role**: Verifies decoder output contract: encoded input is transformed into raw RGBA frames with expected timing and video metadata.
- **Risks / fragility**:
  - Caps include many detailed fields; any default-cap change in plugins/core can cause brittle failures.
  - Multiview/colorimetry string representation is especially sensitive to serialization differences.
  - Assumes per-buffer `GstVideoMeta`; metadata policy changes would fail tests even if decode output is otherwise valid.
- **Study notes**:
  - Odd/even `content-id` split suggests deterministic “new output buffer per input buffer” tracking.
  - Main behavioral delta versus sink log is caps conversion (`x-h264` → `x-raw/RGBA`) and `GstVideoMeta` presence.

