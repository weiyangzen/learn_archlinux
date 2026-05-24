# Research: sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/ipc3/eq_iir/highpass_100hz_0db_48khz.bin

Source group: `group-023057-e15286f79ba9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/ipc3/eq_iir/README.md`

- **Purpose**: Documents how the IIR EQ blob files in this directory were generated.
- **Important symbols/config**:
  - References `example_iir_eq.m` from SOF.
  - Build invocation: `cd tools/tune/eq; octave --no-window-system example_iir_eq.m`
- **Dependencies**:
  - SOF source tree (specifically `tools/tune/eq` and script `example_iir_eq.m`)
  - GNU Octave runtime
- **Integration role**: Serves as provenance/reproducibility metadata for the shipped `.bin` coefficient blobs used by ALSA UCM/SOF IPC3 pipelines.
- **Risks**:
  - No pinning to a SOF commit/version, so future regenerations may differ.
  - No checksum or expected output list for validation.
- **Study notes**:
  - Reproducibility requires matching SOF revision and Octave environment.
  - Script output naming likely maps directly to these preset filenames.

---

### `sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/ipc3/eq_iir/highpass_100hz_0db_48khz.bin`

- **Purpose**: Prebuilt EQ/IIR blob preset for a **100 Hz high-pass** at **48 kHz**, nominal **0 dB** gain profile (from filename).
- **Important symbols/config**:
  - Binary contains `SOF` magic-like marker and fixed-size-looking header region.
  - Filename encodes core tuning parameters (`highpass`, `100hz`, `0db`, `48khz`).
- **Dependencies**:
  - Consumed by SOF IPC3-compatible audio topology/control path.
  - Requires firmware/userspace expecting this blob format.
- **Integration role**: Drop-in DSP coefficient payload for low-frequency roll-off profile in UCM/SOF setups.
- **Risks**:
  - Opaque binary; correctness cannot be reviewed from source text alone.
  - Potential mismatch risk if used with wrong sample rate or incompatible firmware format expectations.
- **Study notes**:
  - Compare with other presets in this folder to confirm only coefficient changes vs header invariants.

---

### `sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/ipc3/eq_iir/highpass_20hz_0db_48khz.bin`

- **Purpose**: Prebuilt **20 Hz high-pass** preset at **48 kHz**, **0 dB** nominal profile.
- **Important symbols/config**:
  - Same apparent container structure/signature style as other blobs (`SOF` marker visible).
  - Parameterization is filename-driven.
- **Dependencies**:
  - SOF IPC3 EQ loader/firmware path and UCM configuration that selects this blob.
- **Integration role**: Minimal low-end cleanup option (subsonic cutoff) while largely preserving audible bass range.
- **Risks**:
  - Binary-only artifact; no embedded human-readable metadata beyond inferred naming.
  - Wrong deployment context (non-48 kHz path) could alter intended filter behavior.
- **Study notes**:
  - Useful baseline preset for least aggressive high-pass among provided variants.

---

### `sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/ipc3/eq_iir/highpass_50hz_0db_48khz.bin`

- **Purpose**: Prebuilt **50 Hz high-pass** preset at **48 kHz**, **0 dB** nominal profile.
- **Important symbols/config**:
  - Shares same apparent SOF blob container pattern as siblings.
  - Filename encodes cutoff/sample-rate/gain intent.
- **Dependencies**:
  - Same SOF IPC3/UCM path as other EQ IIR blobs.
- **Integration role**: Mid-strength low-frequency attenuation option between 20 Hz and 100 Hz presets.
- **Risks**:
  - No textual coefficient visibility; tuning validation requires external tools/runtime testing.
  - Preset misuse may remove desired low-end content depending on endpoint/acoustics.
- **Study notes**:
  - Likely selected per-device/profile tradeoff for rumble suppression vs bass retention.

---

### `sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/ipc3/eq_iir/pass.bin`

- **Purpose**: Pass-through / neutral EQ blob (implied by `pass` name), likely no effective filtering.
- **Important symbols/config**:
  - Same apparent SOF blob framing/signature style as high-pass presets.
  - Filename implies identity transfer behavior.
- **Dependencies**:
  - Same SOF IPC3 loader path and UCM control wiring.
- **Integration role**: “No-op” or baseline EQ state for comparison, fallback, or explicit disable-like routing.
- **Risks**:
  - Assumption of true bypass is filename-based; binary should be validated in DSP tool/runtime if strict neutrality is required.
- **Study notes**:
  - Good control sample when A/B testing effect of high-pass presets in the same chain.

