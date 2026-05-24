# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/validate/pitch/maintain_pitch_with_variable_playback_rates/flow-expectations/log-pitch-src-expected

Source group: `group-024686-388be475442b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/validate/pitch/maintain_pitch_with_variable_playback_rates/flow-expectations/log-pitch-src-expected`

**Purpose**
- Golden expectation log for a GStreamer validate test of pitch-preserving time-stretch at variable playback rates.
- Encodes the exact expected event sequence and per-buffer checksums for comparison against runtime output.

**Important symbols / configuration**
- `CHECKPOINT` markers define test phases: initial setup, playback `1.0`, `2.0`, and `0.5`.
- Core events: `stream-start`, `caps`, `segment`, `eos`.
- Audio caps are fixed: `audio/x-raw`, `F32LE`, `interleaved`, `2 channels`, `44100 Hz`.
- Segment fields of interest: `start/stop`, `flags=0x01`, `applied_rate` (present for `2.0` and `0.5`), and `duration`.
- Buffer verification uses `checksum`, `pts`, and `dur`; timing granularity changes with playback speed.

**Dependencies**
- Explicitly tied to `libSoundTouch` behavior and build mode.
- Repro guidance in file: use `libSoundTouch 2.3.2`, Meson `--force-fallback-for=soundtouch`, default `debugoptimized`.
- Implies sensitivity to DSP implementation and optimization level.

**Integration role**
- Acts as the expected artifact for validate flow checks in the `maintain_pitch_with_variable_playback_rates` test.
- Confirms both timeline semantics (segment/applied_rate/duration) and sample-level output stability (checksums).

**Risks**
- High brittleness: checksum mismatches likely across SoundTouch versions, compiler optimizations, CPU/vectorization differences.
- Float DSP outputs can drift while still being perceptually correct.
- Strict EOS/timestamp expectations can fail on minor scheduler or rounding differences.

**Study notes**
- Compare how `dur` shrinks at `2.0` and grows at `0.5`; verify this matches `applied_rate`.
- Check that reported segment `duration` scales inversely with playback rate (`~8s` at `2.0`, `~32s` at `0.5`).
- Use this file mainly as a deterministic regression oracle, not as a general correctness proof across environments.

