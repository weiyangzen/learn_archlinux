# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/validate/pitch/change_pitch_properties/flow-expectations/log-pitch-src-expected

Source group: `group-024685-beb6828dca08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/validate/pitch/change_pitch_properties/flow-expectations/log-pitch-src-expected`

**Purpose**
- Golden `gst-validate` flow expectation log for the `pitch` test scenario that changes pitch/tempo properties at runtime.
- Verifies exact downstream sequence of events (`stream-start`, `caps`, `segment`, `buffer`, `eos`) and buffer checksums/timestamps per playback mode.

**Important symbols/configuration**
- Reproducibility checkpoint is explicit: `libSoundTouch` **2.3.2**, Meson `--force-fallback-for=soundtouch`, default `debugoptimized`.
- Fixed input caps in log: `audio/x-raw`, `F32LE`, 2 channels, interleaved, `rate=44100`.
- Uses repeated `segment` restarts with `flags=0x01` (seek/update-style segment transitions) for each mode block.
- Checkpoints enumerate behavior slices:
  - Play normally
  - One octave higher / lower
  - 2x faster / 2x slower (same pitch)
  - 2x faster + one octave higher
  - 2x slower + one octave lower

**Dependencies**
- Hard dependency on SoundTouch DSP behavior (checksum output tied to implementation/build).
- Consumed by GStreamer validate test harness in `gst-plugins-bad` pitch validation suite.

**Integration role**
- Acts as regression oracle for property-change correctness under multiple transformations.
- Confirms not only semantic completion (`eos`) but also timing cadence (`pts`, `dur`) and data identity (`checksum`) after transformations.

**Risks**
- Highly brittle across DSP/library/compiler/SIMD differences; false failures likely if SoundTouch version or optimization profile differs.
- Floating-point and platform differences can perturb checksums even when audible behavior is acceptable.
- Last-buffer durations vary per mode; downstream timing-sensitive code can regress subtly without obvious functional breakage.

**Study notes**
- This file is best read as a deterministic contract for one exact toolchain, not a portable audio-truth baseline.
- Distinct duration patterns per checkpoint indicate expected packetization shifts from pitch/tempo processing, useful for spotting timestamp drift or segment math bugs.
- If updating expectations, capture logs with the pinned SoundTouch fallback/build settings first to avoid non-functional churn.

