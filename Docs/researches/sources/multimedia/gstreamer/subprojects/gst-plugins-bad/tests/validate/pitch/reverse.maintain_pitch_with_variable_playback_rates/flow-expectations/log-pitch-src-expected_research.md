# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/validate/pitch/reverse.maintain_pitch_with_variable_playback_rates/flow-expectations/log-pitch-src-expected

Source group: `group-024688-3aed66ee5598`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/validate/pitch/reverse.maintain_pitch_with_variable_playback_rates/flow-expectations/log-pitch-src-expected`

- **Purpose**
  - Golden/expected flow log for a GStreamer validate test case: reverse playback while maintaining pitch under variable playback rates.
  - Encodes the exact expected event sequence and per-buffer checksums/timestamps for comparison during automated validation.

- **Important symbols and configuration captured**
  - `CHECKPOINT` markers define scenario phases:
    - baseline note on reproducibility
    - `Playback speed -1.0`
    - `Playback speed -2.0`
    - `Playback speed -0.5`
  - Event structure expected in each phase:
    - `stream-start`
    - `caps` (`audio/x-raw`, `F32LE`, stereo, interleaved, `rate=44100`)
    - `segment` (reverse via `rate=-1.0`, with `applied_rate` used for effective speed changes)
    - ordered `buffer` lines with SHA1-like `checksum`, `pts`, `dur`
    - `eos`
  - Segment semantics visible in log:
    - reverse timeline (`position=1.0s` down to `0`)
    - speed changes represented by `applied_rate` (`2.0`, `0.5`) while base `rate` remains `-1.0`.

- **Dependencies**
  - Explicitly tied to `libSoundTouch` behavior: validated with **2.3.2**.
  - Build sensitivity note: `debugoptimized` and Meson `--force-fallback-for=soundtouch` recommended for matching checksums.
  - Implicit dependency on deterministic DSP/output framing for checksum stability.

- **Integration role**
  - Lives under `tests/validate/.../flow-expectations`, so it functions as a fixture for validate tooling that diffs actual pipeline output against this expected log.
  - Verifies both control-plane correctness (events/segments) and data-plane correctness (buffer content and timing).

- **Risks / fragility**
  - High fragility to DSP/library/build changes; checksum mismatches can occur without functional regressions.
  - Timestamp/duration granularity is strict; minor buffering/scheduling differences can fail comparisons.
  - Reverse-playback edge buffers (short first/last durations) are sensitive to implementation details.

- **Study notes**
  - The log is a good reference for how reverse playback is expressed in GStreamer segments (`rate=-1`, `position` at stop point).
  - Effective rate changes alter buffer cadence and total duration (`-2.0` halves duration; `-0.5` doubles duration in segment metadata).
  - For debugging failures, first verify SoundTouch version/build mode before investigating algorithmic regressions.

