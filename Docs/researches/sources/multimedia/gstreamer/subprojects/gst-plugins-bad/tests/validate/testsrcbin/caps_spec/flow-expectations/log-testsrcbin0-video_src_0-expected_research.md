# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/validate/testsrcbin/caps_spec/flow-expectations/log-testsrcbin0-video_src_0-expected

Source group: `group-024690-387e883f3e1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/validate/testsrcbin/caps_spec/flow-expectations/log-testsrcbin0-video_src_0-expected`

**Purpose**
- Golden/expected event-flow log for `testsrcbin` validation on pad `video_src_0`.
- Used to assert that negotiated caps and control-event ordering match expected behavior.

**Important symbols/configuration**
- `GstEventStreamStart` with:
  - `GST_STREAM_FLAG_NONE`
  - `group-id=1`
  - stream id `videotestsrc_stream_0`
- `caps` event:
  - `video/x-raw`
  - `format=A444_16LE`
  - `1920x1080`, `framerate=30/1`
  - `interlace-mode=progressive`, `multiview-mode=mono`, `pixel-aspect-ratio=1/1`
- `stream-collection` event with collection shown as `unparented`.
- `segment` event in `TIME` format starting at zero (all timeline fields at `0`, `stop=none`).
- Terminal `eos` event.

**Dependencies**
- GStreamer core event model (`stream-start -> caps -> stream-collection -> segment -> eos`).
- `gst-validate` comparison logic for expected-vs-actual flow logs.
- `testsrcbin`/`videotestsrc` default behavior and caps negotiation.

**Integration role**
- Acts as a strict baseline fixture in validation tests under `caps_spec/flow-expectations`.
- Confirms that this source path emits the expected metadata/control events before EOS.

**Risks**
- Brittle against upstream/default changes in negotiated raw format or resolution/framerate defaults.
- Event ordering assumptions may break if pipeline/test logic changes.
- String-level expectations like `unparented` can fail on representation changes even with equivalent semantics.

**Study notes**
- If this test fails, first diff actual event order and caps fields against this file.
- Focus on where caps are fixed (test setup/caps filter) versus auto-negotiated.
- Verify whether failure is semantic (real regression) or textual/fixture drift.

