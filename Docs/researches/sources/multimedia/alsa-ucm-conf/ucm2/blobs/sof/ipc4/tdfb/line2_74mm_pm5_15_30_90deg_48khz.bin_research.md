# Research: sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/ipc4/tdfb/line2_74mm_pm5_15_30_90deg_48khz.bin

Source group: `group-023061-ff60a95c349d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/ipc4/tdfb/README.md`

- **Purpose**: Minimal provenance/build note for these TDFB blobs; states they are exported from SOF Matlab/Octave tooling.
- **Important symbols/configuration**:
  - References SOF upstream: `https://github.com/thesofproject/sof`
  - Mentions script path/workflow: `src/audio/tdfb/tune; sof_example_all.sh`
- **Dependencies**: Matlab/Octave + SOF source tree and tuning scripts.
- **Integration role**: Documentation anchor for how binary assets under this directory were generated, useful when regenerating/revalidating coefficients.
- **Risks**: No pinned SOF commit, script version, or parameter manifest here, so reproducibility and auditability are weak.
- **Study notes**: To fully trace blob provenance, cross-link this README with the exact SOF commit and specific tune script arguments used for each `.bin`.

## `sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/ipc4/tdfb/line2_50mm_pm5_15_30_90deg_48khz.bin`

- **Purpose**: Precompiled IPC4 TDFB configuration blob for a 2-line/2-channel path, tuned for `48kHz`, with geometry/angle hints in filename (`50mm`, `pm5_15_30_90deg`).
- **Important symbols/configuration**:
  - Contains `SOF4` magic/header (SOF IPC4 blob format indicator).
  - Filename encodes tuning profile dimensions and angles; likely multiple beam patterns packed in one blob.
  - Repeating numeric blocks suggest FIR/filter tables and/or steer presets.
- **Dependencies**: Consumed by SOF firmware + ALSA UCM topology that expects matching IPC4 TDFB payload layout.
- **Integration role**: Runtime beamforming/tuning payload selected by UCM/topology for devices matching this mic spacing/profile.
- **Risks**: Binary-only artifact; hard to diff semantically, easy to mismatch with firmware/topology expectations, and hard to validate without test vectors.
- **Study notes**: Decode with SOF IPC4 tooling (or SOF parser code) to map section boundaries, channel map, and preset count before any retune/replacement.

## `sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/ipc4/tdfb/line2_68mm_pm5_15_30_90deg_48khz.bin`

- **Purpose**: Same class as above, but tuned for `68mm` geometry at `48kHz`.
- **Important symbols/configuration**:
  - `SOF4` header present.
  - Filename indicates angular set `pm5_15_30_90deg`, implying multiple directional presets.
  - Large repeated coefficient-like arrays indicate precomputed filter banks.
- **Dependencies**: SOF IPC4 DSP pipeline and UCM/profile selection logic.
- **Integration role**: Alternative tuned blob for hardware with different mic spacing than 50mm.
- **Risks**: Wrong selection by board profile would degrade capture quality or beam directionality.
- **Study notes**: Compare decoded metadata against `50mm`/`74mm` variants to confirm what actually changes (tap values vs. structure/preset count).

## `sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/ipc4/tdfb/line2_74mm_pm5_15_30_90deg_48khz.bin`

- **Purpose**: 2-line IPC4 TDFB blob tuned for `74mm` geometry, `48kHz`, multi-angle preset set.
- **Important symbols/configuration**:
  - `SOF4` binary signature.
  - Similar structural pattern to other `line2_*_48khz` blobs with different coefficients.
- **Dependencies**: Same SOF/UCM IPC4 binding constraints as other line2 tuned profiles.
- **Integration role**: Hardware-specific beamforming profile for widest spacing among the provided line2 tuned set.
- **Risks**: Coefficients are opaque; regression detection requires acoustic tests, not code review.
- **Study notes**: Treat as one member of a calibrated family (`50/68/74mm`); validation should include profile-selection rules in UCM/topology, not just file presence.

## `sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/ipc4/tdfb/line2_generic_pm10deg_48khz.bin`

- **Purpose**: Generic 2-line `48kHz` TDFB blob with `pm10deg` steering hint, likely a fallback/non-geometry-specific preset.
- **Important symbols/configuration**:
  - `SOF4` header.
  - Filename lacks explicit spacing, suggesting broader applicability.
  - Smaller/less varied content than geometry-specific files may indicate simpler preset set.
- **Dependencies**: SOF IPC4 runtime and UCM route expecting line2 payload.
- **Integration role**: Candidate default when exact mic-spacing match blobs are unavailable.
- **Risks**: “Generic” tuning may be suboptimal versus geometry-specific bins; can mask wrong profile routing.
- **Study notes**: Verify where UCM picks this over specific variants; fallback precedence matters for shipped audio quality.

## `sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/ipc4/tdfb/line2_pass.bin`

- **Purpose**: Minimal “pass-through”/no-op style TDFB blob for line2 path.
- **Important symbols/configuration**:
  - `SOF4` header.
  - Very short payload; lacks large coefficient tables seen in tuned files.
  - Filename `pass` strongly implies bypass behavior.
- **Dependencies**: SOF IPC4 module loader still needs valid blob framing even for pass mode.
- **Integration role**: Safe/default mode, test baseline, or disable-beamforming option while keeping pipeline graph intact.
- **Risks**: If selected unintentionally, beamforming benefits are lost without obvious runtime error.
- **Study notes**: Confirm in topology/UCM controls whether `pass` is explicit user/debug option or automatic fallback.

## `sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/ipc4/tdfb/line4_pass.bin`

- **Purpose**: Pass-through/no-op blob analogous to `line2_pass.bin`, but for line4 (likely 4-channel/4-line config).
- **Important symbols/configuration**:
  - `SOF4` header.
  - Payload larger than `line2_pass`, consistent with additional channel-path descriptors.
  - Filename `line4_pass` indicates channel/topology variant plus bypass intent.
- **Dependencies**: IPC4 pipeline expecting line4 blob format.
- **Integration role**: Non-beamforming baseline for 4-line input topology; useful for diagnostics and fallback.
- **Risks**: Silent functional downgrade if mistakenly mapped as production default.
- **Study notes**: Cross-check with UCM verb/device routes for when line4 path is active and whether a tuned line4 counterpart exists elsewhere in tree.

