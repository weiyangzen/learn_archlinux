# Research: sources/multimedia/alsa-utils/speaker-test/samples/Rear_Center.wav

Source group: `group-023249-7d63f59f6fcf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-utils/speaker-test/samples/Rear_Center.wav`

- **Purpose**
  - Channel-identification WAV asset for `speaker-test`, intended to verify/reveal the **rear-center** output path in multichannel setups.

- **Important symbols / configuration (from RIFF header)**
  - `RIFF` / `WAVE` container with `fmt ` and `data` chunks.
  - `fmt` appears to encode standard PCM settings:
    - Audio format: PCM (`1`)
    - Channels: mono (`1`)
    - Bits per sample: 16-bit
    - Block align: 2 bytes
    - Byte rate shown as `0x00015888`-like pattern (consistent with 44.1 kHz mono 16-bit).
  - `data` chunk present with substantial sample payload (roughly ~126 KB order of magnitude).

- **Dependencies**
  - Consumed by ALSA utils `speaker-test` runtime and audio output stack (ALSA/Pulse/PipeWire path underneath).
  - No code-level symbols; this is a binary media dependency.

- **Integration role**
  - Packaged sample referenced by channel name (`Rear_Center`) in `speaker-test/samples`.
  - Supports user-facing spatial verification during surround-channel tests.

- **Risks**
  - Binary corruption or accidental text-mode edits will break playback/parsing.
  - Naming/path changes can silently break channel-to-file lookup behavior.
  - If sample-rate/format differs from expected assets, perceived loudness/timbre may vary across channels.

- **Study notes**
  - Verify metadata with `soxi`/`ffprobe` and validate waveform duration/level against sibling channel files.
  - Confirm runtime mapping by running `speaker-test` in WAV/sample mode and checking the announced/output channel alignment.

---

## `sources/multimedia/alsa-utils/speaker-test/samples/Rear_Left.wav`

- **Purpose**
  - Channel-identification WAV asset for `speaker-test`, targeting the **rear-left** speaker path.

- **Important symbols / configuration (from RIFF header)**
  - `RIFF` / `WAVE` with `fmt ` + `data` chunks.
  - `fmt` indicates PCM mono 16-bit structure (same class as other speaker-test samples).
  - Header pattern and byte-rate fields are consistent with the same sampling family as `Rear_Center.wav` (likely 44.1 kHz mono 16-bit).
  - `data` chunk size is close to the rear-center asset (~126 KB scale), suggesting comparable clip duration.

- **Dependencies**
  - Binary media dependency loaded by `speaker-test`; relies on host audio backend for rendering.
  - Works as part of the sample set in `speaker-test/samples`.

- **Integration role**
  - File-name semantics (`Rear_Left`) are part of channel routing UX: user hears rear-left cue and confirms physical speaker mapping.

- **Risks**
  - Any mismatch between filename and intended channel semantics can cause false-positive hardware setup validation.
  - Asset-level inconsistencies (gain, noise floor, clipping) across channels can confuse diagnostics.
  - Binary diffs are opaque; regressions are easy to miss without audio checks.

- **Study notes**
  - Compare duration/peak/RMS with other positional files to ensure consistent test experience.
  - Keep asset checks in binary-safe tooling (`file`, `soxi`, `ffprobe`, waveform viewers) rather than text inspection.

