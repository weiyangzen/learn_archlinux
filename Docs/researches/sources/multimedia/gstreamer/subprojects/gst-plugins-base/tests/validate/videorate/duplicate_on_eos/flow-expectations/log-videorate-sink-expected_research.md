# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/duplicate_on_eos/flow-expectations/log-videorate-sink-expected

Source group: `group-024903-eff85eaea7e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/duplicate_on_eos/flow-expectations/log-videorate-sink-expected`

- **Purpose**
  - Golden expected sink-side event/buffer trace for a `videorate` validate scenario focused on `duplicate_on_eos` behavior.
  - Captures what downstream of `videorate` should observe after a flush/segment restart and bounded segment stop (`3s`).

- **Important symbols / configuration signals**
  - `caps`: `video/x-raw`, `I420`, `320x240`, sink framerate shown as `1/1`.
  - Segment phases:
    - Initial open segment (`stop=none`), then `flush-start`/`flush-stop reset-time=true`.
    - New segment with `stop=0:00:03.000000000`, `flags=0x01` (segment flag present).
  - Buffers use `content-id=0,1,2`; first in each segment marked `flags=discont`.

- **Dependencies**
  - Depends on GStreamer event model (`stream-start`, `caps`, `segment`, `flush-*`, `eos`) and validate log comparison.
  - Implicit dependency on `videorate` duplicating/spacing behavior and segment handling.

- **Integration role**
  - Acts as assertion fixture for sink pad flow expectations in the validate test suite.
  - Verifies timeline reset correctness and that post-flush output reaches EOS with expected 1 Hz pacing and three logical frames in the bounded segment.

- **Risks / fragility**
  - Highly timing/format-sensitive: minor changes in segment math, discont policy, or caps negotiation can break expectation text.
  - `flags=0x01` is numeric and can become brittle if enum rendering changes.

- **Study notes**
  - Compare with src expectation to understand transformation: sink is sparse (1 fps), while src-side log is dense (30 fps with many gaps).
  - The repeated `content-id` sequence across segments indicates restart semantics after flush/reset-time.


### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/duplicate_on_eos/flow-expectations/log-videorate-src-expected`

- **Purpose**
  - Golden expected src-side trace from `videorate` in the same `duplicate_on_eos` test, showing frame synthesis/gap signaling at output rate.

- **Important symbols / configuration signals**
  - `caps`: same raw format/resolution as sink, but framerate is `30/1` at this point.
  - Buffer cadence: ~`33.333ms` durations, continuous PTS from `0` to just before `3s`.
  - `flags=gap` dominates duplicated/interpolated slots; non-gap buffers appear at key `content-id` anchor points.
  - Flush-reset sequence mirrors sink log, with bounded segment `stop=3s`.

- **Dependencies**
  - GStreamer buffer flag semantics (`discont`, `gap`) and deterministic PTS stepping.
  - Validate framework expects exact textual flow order/content.

- **Integration role**
  - Validates `videorate` upstream-facing output behavior: converts sparse real content into dense stream timing, while marking synthetic continuity via `gap`.
  - Confirms EOS handling under bounded segment: output runs up to segment stop and then emits EOS.

- **Risks / fragility**
  - Very sensitive to rounding (`0.033333333` vs `0.033333334`) and off-by-one frame decisions near segment/EOS boundaries.
  - Any internal policy change in how duplicates are flagged (`gap` vs normal) or where real frame handoff occurs will invalidate fixture.

- **Study notes**
  - `content-id` progression (`0 -> 1 -> 2`) identifies original frame sources; long `gap` runs show duplication stretches.
  - Useful for debugging EOS-edge duplication bugs: inspect transition around `2.033333333` where `content-id=2` appears without `gap`, then resumes gapped cadence until EOS.

