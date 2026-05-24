# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/uridecodebin/uridecodebin_source_with_several_srcpads.validatetest

Source group: `group-024203-b1d02a3ed34a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/uridecodebin/uridecodebin_source_with_several_srcpads.validatetest`

**Purpose**
- Defines a GStreamer validate test case that checks `uridecodebin` behavior when the source produces multiple output streams/pads (video + audio) from a single URI.

**Important symbols / configuration**
- `meta.args` contains one pipeline launch string:
  - `uridecodebin uri="ges:+track video +track audio +test-clip blue d=1.0" name=d ! fakesink d. ! fakesink`
- `name=d` lets the pipeline reference multiple dynamic source pads from the same element (`d` and `d.` usage).
- URI uses a `ges:` scheme with:
  - `+track video`
  - `+track audio`
  - `+test-clip blue d=1.0`

**Dependencies**
- `uridecodebin` element (GStreamer playback/decode stack).
- GES URI handling (`ges:`), implying GES support/plugins must be present.
- `fakesink` for non-rendering consumption of output streams.
- GStreamer validate testsuite harness that consumes `.validatetest` files.

**Integration role**
- Part of `gst-integration-testsuites` validate coverage for `uridecodebin`.
- Specifically exercises multi-pad linking behavior (one decodebin-like source feeding more than one downstream branch).

**Risks / fragility**
- Dynamic pad timing/link behavior can be flaky if environment/plugin setup differs.
- Test depends on `ges:` URI support; missing GES components may cause failure unrelated to core `uridecodebin` logic.
- Minimal sink graph (`fakesink`) validates flow/linking, not decode quality/content correctness.

**Study notes**
- Key scenario to remember: one `uridecodebin` instance outputting multiple streams and being linked to multiple sinks.
- Useful reference when debugging dynamic pad creation/linking issues in playback pipelines.


