# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/audiotestsrc/reverse/flow-expectations/log-asink-sink-expected

Source group: `group-024886-2350937eb244`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/audiotestsrc/reverse/flow-expectations/log-asink-sink-expected`

- **Purpose**
  - Golden “expected sink log” for a GstValidate reverse-playback test (`audiotestsrc/reverse`), used to assert exact event/buffer flow at the sink.

- **Important symbols / configuration captured**
  - Stream setup: `stream-start` (group-id `1`), raw audio `caps` (`S16LE`, mono, `44100` Hz, interleaved), initial `segment` in `TIME`.
  - Metadata: `tag` includes description `"audiotest wave"`.
  - Reverse playback markers: `flush-start`/`flush-stop(reset-time=true)` followed by `segment` with `rate=-1.0`, explicit `stop` and `position`.
  - Buffer cadence appears in two phases:
    - Reverse from `0.5s` with ~`0.023219955s` buffers (plus tail fragment at `0.012380952s`).
    - Reverse from `1.0s` with fixed `0.1s` buffers.
  - All listed buffers carry `flags=discont`.
  - Each reverse phase ends with `eos`.

- **Dependencies**
  - Consumed by GStreamer validate/flow-expectation comparison machinery (text log parser + matcher).
  - Semantically tied to `audiotestsrc` output behavior, segment/seek handling, and sink event ordering in `gst-plugins-base` test infrastructure.

- **Integration role**
  - Regression oracle for reverse seeks/segments: validates ordering of flush/segment/eos and descending PTS progression under negative playback rate.

- **Risks / brittleness**
  - High sensitivity to tiny timestamp/duration rounding changes.
  - Serialized tag/caps formatting and escaping differences can fail matching.
  - Assumes exact discontinuity flag behavior; element-level policy changes could invalidate expectations without functional breakage.

- **Study notes**
  - Key invariant is not just reverse PTS order, but the full control-flow sequence around each reverse segment.
  - The two reverse phases suggest distinct seek/window scenarios (0.5s then 1.0s) with different chunking behavior, both intentionally captured as baseline expectations.

