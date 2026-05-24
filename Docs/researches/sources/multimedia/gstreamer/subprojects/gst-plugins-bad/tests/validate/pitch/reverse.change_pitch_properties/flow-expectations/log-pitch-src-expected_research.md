# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/validate/pitch/reverse.change_pitch_properties/flow-expectations/log-pitch-src-expected

Source group: `group-024687-e8dd82c0b424`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/validate/pitch/reverse.change_pitch_properties/flow-expectations/log-pitch-src-expected`

**Purpose**
- Golden `flow-expectations` log for a GStreamer validate test of `pitch` in **reverse playback** (`rate=-1.0`) while changing pitch/tempo-related properties between checkpoints.
- Encodes the exact expected event/buffer sequence at the pitch source pad: stream-start, caps, segment(s), buffer checksums+timestamps, EOS.

**Important symbols / configuration captured**
- `CHECKPOINT` markers define scenario phases:
  - Play normally
  - One octave higher
  - One octave lower
  - Twice faster same pitch
  - Twice slower same pitch
  - Twice faster + one octave higher
  - Twice slower + one octave lower
- Core event schema:
  - `event stream-start`
  - `event caps: audio/x-raw, F32LE, interleaved, stereo, 44100 Hz`
  - `event segment` with explicit `start/stop/time/position/duration`, and reverse `rate=-1.000000`
  - `event eos`
- Buffer expectations are pinned by:
  - `checksum=<sha1-like digest>`
  - `pts`
  - `dur`
- Determinism note at top:
  - Expected checksums depend on **libSoundTouch version/build optimization**
  - Baseline used: `libSoundTouch 2.3.2`, Meson `debugoptimized`, `--force-fallback-for=soundtouch`

**Dependencies**
- GStreamer validate flow-expectation comparison machinery.
- `gst-plugins-bad` `pitch` behavior.
- `libSoundTouch` implementation/version and compiler optimization profile.

**Integration role**
- Acts as a strict oracle for regression detection in reverse-playback pitch/tempo transformations.
- Verifies both control-plane behavior (segments/events) and data-plane output (per-buffer checksum/timing).

**Risks / fragility**
- High brittleness to DSP/library/build changes (explicitly documented): checksum drift can fail tests without functional regressions.
- Checksum-based diffs are low explainability; failures need deeper waveform/timestamp inspection.
- Timing edge sensitivity at segment boundaries (first/last short buffers) can vary with implementation details.

**Study notes**
- Reverse seeks are consistently represented by `rate=-1.0` segment events with descending PTS toward segment start.
- Different checkpoints show distinct buffer duration patterns (roughly ~32 ms / ~41 ms / ~65 ms / ~82 ms classes), indicating property-driven output cadence changes.
- Combined transformations (“faster+higher”, “slower+lower”) are validated as separate golden phases, not inferred from single-property baselines.

