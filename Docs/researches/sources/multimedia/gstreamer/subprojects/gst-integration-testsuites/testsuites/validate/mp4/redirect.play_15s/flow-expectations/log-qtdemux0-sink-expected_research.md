# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/mp4/redirect.play_15s/flow-expectations/log-qtdemux0-sink-expected

Source group: `group-024183-e08805f41707`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/mp4/redirect.play_15s/flow-expectations/log-qtdemux0-sink-expected`

**Purpose**
- Golden expected event trace for `qtdemux0` sink in the `redirect.play_15s` MP4 validate scenario.
- Verifies basic startup and termination behavior on this sink path without seeking/flush cycles.

**Important symbols / configuration**
- `stream-start` appears twice with `GST_STREAM_FLAG_NONE`, `group-id=1`.
- `caps`: `video/quicktime` (container-level caps at sink boundary).
- `segment`: `format=BYTES`, `start=0`, `position=0`, `duration=169`.
- `eos` present, no flush events.

**Dependencies**
- GStreamer event model (`GstEventStreamStart`, segment/eos semantics).
- `qtdemux` behavior under integration test harness comparison of expected vs actual logs.

**Integration role**
- Acts as a strict baseline for one demux instance in redirect playback validation.
- Confirms that this branch is short/simple: init → bytes segment from zero → EOS.

**Risks / fragility**
- Duplicate `stream-start`/`caps` may be intentional but could look anomalous; test is sensitive to exact ordering/count.
- Byte-duration (`169`) is tiny and highly fixture-specific; small media changes will break expectation.

**Study notes**
- Contrast this file with `qtdemux1` expected log: this one has no `flush-start/flush-stop` and no nonzero segment restarts.


### FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/mp4/redirect.play_15s/flow-expectations/log-qtdemux1-sink-expected`

**Purpose**
- Golden expected event trace for `qtdemux1` sink in the same redirect scenario.
- Validates redirect/seek-like control flow via explicit flush and segment reconfiguration.

**Important symbols / configuration**
- `stream-start` twice with `group-id=2` and `GST_STREAM_FLAG_NONE`.
- `caps`: `video/quicktime`.
- Initial `segment` in `BYTES` from `start=0`, `duration=15361432`.
- Two flush cycles:
  - `flush-start` → `flush-stop(reset-time=true)` → new segment at `start=15360036`, `flags=0x01`.
  - `flush-start` → `flush-stop(reset-time=true)` → new segment at `start=28`, `flags=0x01`.
- Final `eos`.

**Dependencies**
- GStreamer flush/segment contract (`reset-time=true` effects, segment restart after flush).
- `qtdemux` + test harness event log comparator.

**Integration role**
- Encodes expected complex control flow for redirected MP4 playback path: initial read, reposition near end, then reposition near start, then EOS.
- Complements `qtdemux0` by covering nontrivial timeline/offset transitions.

**Risks / fragility**
- Exact byte offsets (`15360036`, `28`) and ordering are brittle against media fixture or demux implementation changes.
- `flags=0x01` is opaque in this file; semantic meaning depends on GStreamer segment flag definitions and can be misread without enum lookup.

**Study notes**
- Key behavioral discriminator vs `qtdemux0`: presence of flush-reset cycles and multiple segment restarts.
- Useful for diagnosing redirect regressions where EOS still occurs but reposition events differ.

