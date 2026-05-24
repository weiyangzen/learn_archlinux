# Research: sources/multimedia/sof/src/audio/sound_dose/tune/sof_sound_dose_time_domain_filters.m

Source group: `group-025801-276081336b28`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/audio/sound_dose/tune/sof_sound_dose_blobs.m`

- **Purpose**
  - Generates Sound Dose configuration blobs and exports them in two forms:
    - topology include `.conf` snippets under `tools/topology/topology2/include/components/sound_dose`
    - ALSA control text blobs under `tools/ctl/ipc4/sound_dose`
  - Covers preset variants for sensitivity, volume, gain, plus an init/data blob.

- **Important symbols/config**
  - `bytes_control_param_id = 202`: explicit param ID used for `setup_data_init.conf`.
  - `sof_sound_dose_build_blob(param_values, blob_param_id)`: builds ABI header + packed int16 payload.
  - `short2byte(word)`: little-endian 16-bit packing.
  - Hardcoded presets: `[10000 0]`, `[0 0]`, `[-1000 0]` with mode-like second arg `0/1/2`.

- **Dependencies**
  - Path-injected helper set: `../../../../tools/tune/common` via `addpath`.
  - External functions assumed from SOF tooling: `sof_get_abi`, `sof_tplg2_write`, `sof_alsactl_write`.
  - Relies on relative filesystem layout from `src/audio/sound_dose/tune`.

- **Integration role**
  - Produces artifacts consumed by topology/control deployment for IPC4 sound dose component setup.
  - Acts as an offline generator script, not runtime DSP logic.

- **Risks**
  - Relative paths are brittle if run from wrong directory.
  - Duplicate `sof_tools/sof_tplg` setup may drift if edited inconsistently.
  - `int16` packing can clip if future params exceed range.
  - Endianness is implicit in manual byte packing.

- **Study notes**
  - Verify consumer expects signed 16-bit and little-endian order.
  - Track meaning/unit of values like `10000` and `-1000` (likely scaled dB-related) in receiving component docs.
  - Confirm `blob_param_id=0/1/2` semantics in IPC4/control ABI.

---

### `sources/multimedia/sof/src/audio/sound_dose/tune/sof_sound_dose_ref.m`

- **Purpose**
  - Reference analysis script to compute per-second MEL-like level output from an audio clip using A-weighting time-domain filters.

- **Important symbols/config**
  - `tc = 1.0`: 1-second integration window.
  - Input clip: `"/usr/share/sounds/alsa/Front_Right.wav"`.
  - Loads `sof_sound_dose_time_domain_filters.mat` (`b_iir`, `a_iir`, `b_fir`).
  - Offsets: `dbfs_offs = 3.01`, `dbfs_offs_weight_filters = 3`.
  - Stereo adjustment: `mel = mel - 1.5 * num_channels` when multichannel.
  - Outputs/inspection: `l_dbfs_all`, `mel_all`, `mel_all_rnd`, plus plots.

- **Dependencies**
  - MATLAB/Octave signal functions (`audioread`, `filter`, plotting).
  - MAT file produced by `sof_sound_dose_time_domain_filters.m`.

- **Integration role**
  - Validation/reference tool to inspect expected MEL behavior and per-channel level trends.
  - Useful for tuning and regression sanity checks outside firmware runtime.

- **Risks**
  - Hardcoded input path may not exist on all systems.
  - Uses variable name `sum`, shadowing built-in.
  - Assumes filter MAT file exists and matches sample rate/content.
  - Fixed offsets may hide calibration mismatch if reused blindly.

- **Study notes**
  - Compare this reference MEL math against in-firmware implementation for exact parity.
  - Test mono/stereo and non-48k assets to understand normalization behavior.
  - Record why 3.01/3 dB constants are used (calibration rationale).

---

### `sources/multimedia/sof/src/audio/sound_dose/tune/sof_sound_dose_time_domain_filters.m`

- **Purpose**
  - Designs and exports A-weighting-oriented EQ filters for sound dose processing, then emits:
    - C headers for firmware (`sound_dose_fir_*.h`, `sound_dose_iir_*.h`)
    - ALSA IPC4 control blobs (`tools/ctl/ipc4/eq_fir|eq_iir/*.txt`)
    - MAT file (`sof_sound_dose_time_domain_filters.mat`) for reference scripts.

- **Important symbols/config**
  - Rates generated: `48e3` and `44.1e3`.
  - Current enable flags in `sound_dose_filters`: `enable_iir = 1`, `enable_fir = 0` (IIR-only path active).
  - IIR normalization: `iir_norm_type='1k'`, `iir_norm_offs_db=-3`.
  - FIR config present but disabled (`fir_length=31`, etc.).
  - Target response derived from `func_a_weight_db` (IEC A-weight approximation).
  - Custom PEQ stack in `eq.peq` (HP/PN/HS stages).
  - Exports max 2-channel config with shared response (`assign_response=[0 0]`).

- **Dependencies**
  - Octave `signal` package when in Octave.
  - Added paths:
    - `../../eq_iir/tune`
    - `../../../../tools/tune/common`
  - External SOF EQ tooling: `sof_eq_defaults`, `sof_eq_compute`, blob quant/merge/pack/export helpers, `sof_alsactl_write`, plotting helpers.

- **Integration role**
  - Central filter-coefficient generation step feeding both firmware include assets and control-plane artifacts.
  - Upstream producer for `sof_sound_dose_ref.m` validation MAT coefficients.

- **Risks**
  - Script signature has `fs` input but top-level ignores it (always generates 48k + 44.1k), which may confuse callers.
  - Relative path dependence and `addpath/rmpath` hygiene required.
  - FIR disabled: any downstream expectation of FIR contribution can drift.
  - `save sof_sound_dose_time_domain_filters.mat ...` writes in current working directory, not script directory.

- **Study notes**
  - Clarify whether runtime always uses exported IIR blobs or compiled headers by platform.
  - Validate designed response against IEC tolerance bands if compliance matters.
  - Consider making output paths absolute-from-script to reduce cwd sensitivity.

