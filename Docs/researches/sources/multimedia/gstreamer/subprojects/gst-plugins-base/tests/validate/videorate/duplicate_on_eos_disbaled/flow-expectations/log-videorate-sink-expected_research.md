# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/duplicate_on_eos_disbaled/flow-expectations/log-videorate-sink-expected

Source group: `group-024904-cc940664e212`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/duplicate_on_eos_disbaled/flow-expectations/log-videorate-sink-expected`

- **Purpose**
  - Golden expected event/buffer trace at the `videorate` sink side for the `duplicate_on_eos_disbaled` validate case.
  - Verifies upstream flow shape across initial playback, flush/reset, second segment, and EOS.

- **Important symbols / configuration**
  - Events: `stream-start`, `caps`, `segment`, `flush-start`, `flush-stop(reset-time=true)`, second `segment` (`flags=0x01`, `stop=2s`), `eos`.
  - Sink caps/framerate is `1/1` (sparse input cadence), format `I420`, `320x240`.
  - Buffers: only `content-id=0` and `content-id=1`, each `dur=1s`; first buffer marked `discont`.
  - After flush, sequence restarts similarly (again `content-id=0`, `content-id=1`).

- **Dependencies**
  - Depends on GStreamer core event semantics (segment/flush/EOS) and gst-validate flow-log comparison.
  - Coupled to `videorate` test pipeline timing and content-id tagging in fixtures.

- **Integration role**
  - Acts as baseline for sink-pad behavior before/around rate conversion logic; confirms test setup and timeline reset behavior are correct.

- **Risks**
  - Highly sensitive to timestamp formatting and minor event-order changes.
  - `flags=0x01` meaning is numeric here; semantic drift in logging could break test without behavioral regression.

- **Study notes**
  - This file is mainly about **control flow correctness** (flush/segment/EOS) rather than frame multiplication.
  - Useful anchor when triaging whether failures originate upstream vs. `videorate` output logic.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/duplicate_on_eos_disbaled/flow-expectations/log-videorate-src-expected`

- **Purpose**
  - Golden expected trace at the `videorate` source side, validating output frame cadence and EOS behavior when duplicate-on-EOS is disabled.

- **Important symbols / configuration**
  - Src caps/framerate is `30/1` (rate-converted output).
  - Same control events as sink log: startup, flush/reset, second bounded segment (`stop=2s`), then EOS.
  - Output pattern:
    - Real frame then many `flags=gap` frames at ~33.333ms spacing.
    - `content-id` transitions from `0` to `1` midstream.
    - Stream ends at EOS without extending output to segment end with extra tail duplication.

- **Dependencies**
  - Depends on `videorate` duplication/gap-generation behavior and gst-validate exact-flow matching.
  - Relies on precise PTS/duration rounding (`0.033333333/334`) in textual logs.

- **Integration role**
  - Core oracle for this scenario: confirms that `videorate` maintains 30fps timeline via gap buffers but does **not** pad extra frames at EOS under this config/test intent.

- **Risks**
  - Fragile to rounding/quantization differences and implementation details of gap marking.
  - Potential confusion from directory typo `duplicate_on_eos_disbaled` (spelling) when searching/automating.

- **Study notes**
  - Compare with sink expected log to separate input cadence (`1/1`) from output cadence (`30/1`).
  - For regressions, first check: event ordering, first-discont handling, gap run length, and whether EOS triggers unintended tail fill.

