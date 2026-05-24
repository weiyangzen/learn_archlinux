# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/compositor/renogotiate_failing_unsupported_src_format.validatetest

Source group: `group-024887-b4b9e5f8466a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/compositor/renogotiate_failing_unsupported_src_format.validatetest`

**Purpose**
- Defines a `gst-validate` scenario for compositor renegotiation failure behavior when one input source format is changed to an unsupported format mid-run.

**Important Symbols / Configuration**
- `meta.args`: Inline pipeline with:
  - `videotestsrc num-buffers=20` (twice)
  - each initially constrained to `video/x-raw,format=I420`
  - one branch includes `capssetter name=cs` before `compositor name=c`
  - compositor output to `fakesink sync=true`
- `handles-states=true`: scenario script controls/observes state transitions.
- Actions:
  - `play`
  - `crank-clock, repeat=10`
  - `set-properties, cs::caps="video/x-raw,format=ARGB64"`
  - `crank-clock, repeat=11`
  - `play` (final state command)

**Dependencies**
- GStreamer elements: `videotestsrc`, `capsfilter`, `capssetter`, `compositor`, `fakesink`.
- `gst-validate` scenario runner and clock-cranking support.

**Integration Role**
- Lives in compositor validate tests as a targeted renegotiation edge-case/regression test.
- Exercises dynamic caps change on one compositor sink pad while another source stays I420.

**Risks / Fragility**
- Time/step sensitivity: exact `crank-clock` repeats may hide/expose racey renegotiation behavior.
- No explicit inline assertions in this file; expected pass/fail semantics rely on harness behavior and test naming.
- Filename typo (`renogotiate`) may reduce discoverability but not runtime effect.

**Study Notes**
- Compare with sibling compositor validate tests to confirm expected outcome semantics (error vs graceful continuation).
- Check compositor-supported formats in this repo version to verify why `ARGB64` is considered unsupported in this context.

