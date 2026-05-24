# Research: sources/multimedia/sof/tools/ctl/ipc4/eq_iir/highpass_40hz_40db_48khz.txt

Source group: `group-026144-962ad9d33b86`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/tools/ctl/ipc4/eq_iir/bandpass.txt`
- **Purpose:** IPC4 IIR-EQ preset blob for a 48 kHz band-pass effect, intended for `sof-ctl` binary kcontrol writes.
- **Important symbols/config:** 39 x `uint32` CSV words; TLV header starts with `3` (`SOF_CTRL_CMD_BINARY`), IPC4 ABI magic `877023059` (`SOF_IPC4_ABI_MAGIC`), config shows `channels_in_config=2`, `number_of_responses=1`, and response header `num_sections=2` (two biquads).
- **Dependencies:** Parsed by SOF EQ-IIR runtime (`struct sof_eq_iir_config` / `struct sof_eq_iir_header` / `struct sof_eq_iir_biquad`); produced by EQ tuning/packing scripts (`sof_eq_iir_blob_quant` + `sof_eq_iir_blob_pack` flow).
- **Integration role:** Loadable via `sof-ctl -i 4 ... -s .../bandpass.txt` into “IIR Eq bytes” controls; equivalent bytes also appear in topology component include files.
- **Risks:** Manual edits must keep size/count fields coherent (`word2`, ABI `size`, config `size`, section counts); negative shifts are stored as unsigned two’s-complement.
- **Study notes:** This file is structurally identical to other 2-section presets (e.g., `bassboost.txt`) with different coefficient/gain tuples.

### `sources/multimedia/sof/tools/ctl/ipc4/eq_iir/bassboost.txt`
- **Purpose:** IPC4 IIR-EQ bass-boost preset blob (48 kHz design family).
- **Important symbols/config:** Same 39-word layout as `bandpass`; `channels=2`, `responses=1`, `num_sections=2`; tail words encode two biquad blocks including per-section `output_shift`/`output_gain`.
- **Dependencies:** Same EQ-IIR UAPI structs and `sof-ctl` TLV/ABI handling.
- **Integration role:** Default “effect” preset option for runtime control changes without topology rebuild.
- **Risks:** Coefficients are fixed-point (`Q2.30` + gain `Q2.14`); text-level decimal edits are easy to corrupt if scale/quantization rules are not followed.
- **Study notes:** Matches the generator pattern from `sof_example_iir_eq.m` example “Bass boost”.

### `sources/multimedia/sof/tools/ctl/ipc4/eq_iir/flat.txt`
- **Purpose:** Flat-response EQ preset (active EQ path with neutral response).
- **Important symbols/config:** 32-word blob; `channels=2`, `responses=1`, assign vector `[0,0]`; one biquad section with flat coefficients and unity-like scaling.
- **Dependencies:** IPC4 ABI + SOF EQ-IIR parser.
- **Integration role:** Neutral baseline preset where EQ stays enabled but response is effectively flat.
- **Risks:** Easy to confuse with `pass.txt`; behavior differs because channel assignment is active (`0`) vs disabled (`-1`).
- **Study notes:** Good reference file for decoding 1-section blob layout.

### `sources/multimedia/sof/tools/ctl/ipc4/eq_iir/highpass_20hz_0db_48khz.txt`
- **Purpose:** 20 Hz high-pass, 0 dB variant at 48 kHz.
- **Important symbols/config:** 32 words; one response/one biquad; same header skeleton as `flat.txt` with different `a/b` coefficients.
- **Dependencies:** Same EQ-IIR fixed-point runtime contract.
- **Integration role:** Capture/playback low-cut preset used in multiple topology presets.
- **Risks:** Frequency/sample-rate is encoded only by filename + coefficients; metadata inside blob does not self-describe “20 Hz / 48 kHz”.
- **Study notes:** Compare with 30/40/50 Hz files to isolate coefficient-only frequency changes.

### `sources/multimedia/sof/tools/ctl/ipc4/eq_iir/highpass_30hz_0db_48khz.txt`
- **Purpose:** 30 Hz high-pass, 0 dB, 48 kHz.
- **Important symbols/config:** Same 32-word single-biquad structure; identical control scaffolding to other `_0db_48khz` high-pass presets.
- **Dependencies:** Same as above.
- **Integration role:** Alternate low-cut strength without control-schema changes.
- **Risks:** Copy/paste drift between similarly named files is a maintenance risk.
- **Study notes:** Coefficients match the first section used in some multi-section presets, confirming shared design primitives.

### `sources/multimedia/sof/tools/ctl/ipc4/eq_iir/highpass_40hz_0db_48khz.txt`
- **Purpose:** 40 Hz high-pass baseline (0 dB) at 48 kHz.
- **Important symbols/config:** 32-word, one-section blob; shift/gain tail is neutral (`0`, `32690`-class gain).
- **Dependencies:** SOF EQ-IIR IPC4 blob parser + `sof-ctl`.
- **Integration role:** Common default high-pass in topology2 platform configs.
- **Risks:** If this baseline changes, many capture chains may shift tonal balance.
- **Study notes:** Serves as coefficient base for 40 Hz boosted variants below.

### `sources/multimedia/sof/tools/ctl/ipc4/eq_iir/highpass_40hz_20db_48khz.txt`
- **Purpose:** 40 Hz high-pass with added gain staging (~20 dB class variant) at 48 kHz.
- **Important symbols/config:** Same biquad coefficients as `highpass_40hz_0db_48khz.txt`; only `output_shift`/`output_gain` differ (`4294967292` = `-4` shift).
- **Dependencies:** Fixed-point shift/gain interpretation in firmware.
- **Integration role:** Reuses same filter poles/zeros, changes effective level handling.
- **Risks:** Boost variants increase clipping/headroom sensitivity in downstream 16/24-bit paths.
- **Study notes:** Useful for understanding how SOF separates spectral shape (a/b) from level compensation (shift/gain).

### `sources/multimedia/sof/tools/ctl/ipc4/eq_iir/highpass_40hz_30db_48khz.txt`
- **Purpose:** 40 Hz high-pass with stronger gain staging (~30 dB class).
- **Important symbols/config:** Same section coefficients as 40 Hz base; different terminal scaling (`output_shift=4294967291` = `-5`).
- **Dependencies:** Same.
- **Integration role:** Higher-boost capture conditioning option.
- **Risks:** Higher gain magnifies noise floor and overload risk.
- **Study notes:** Good comparative sample vs 20 dB/40 dB files for quantized gain behavior.

### `sources/multimedia/sof/tools/ctl/ipc4/eq_iir/highpass_40hz_40db_48khz.txt`
- **Purpose:** 40 Hz high-pass with strongest listed boost (~40 dB class).
- **Important symbols/config:** Same filter coefficients; `output_shift=4294967289` (`-7`) and adjusted `output_gain`.
- **Dependencies:** Same runtime decode path.
- **Integration role:** Extreme pre-emphasis/gain-use case preset.
- **Risks:** Highest saturation risk; requires careful end-to-end headroom validation.
- **Study notes:** Demonstrates that large gain deltas are encoded compactly via shift+gain, not new pole/zero sets.

### `sources/multimedia/sof/tools/ctl/ipc4/eq_iir/highpass_50hz_0db_48khz.txt`
- **Purpose:** 50 Hz high-pass, 0 dB, 48 kHz.
- **Important symbols/config:** Standard 32-word single-biquad layout; frequency-specific coefficients.
- **Dependencies:** Same.
- **Integration role:** Most aggressive low-cut among the listed 0 dB high-pass presets.
- **Risks:** Can audibly thin low-frequency content in full-range playback/capture contexts.
- **Study notes:** Pairs with 20/30/40 Hz variants for sweep-based A/B tuning.

### `sources/multimedia/sof/tools/ctl/ipc4/eq_iir/loudness.txt`
- **Purpose:** Multi-response loudness preset blob (includes at least passthrough-like and loudness responses).
- **Important symbols/config:** 61-word blob; `channels_in_config=4`, `number_of_responses=2`, assign vector maps all channels to response `1`; response blocks decode as one 1-section response plus one 3-section response.
- **Dependencies:** Firmware support for response lookup/assignment across channels.
- **Integration role:** Enables preset switching semantics in one blob (multiple responses embedded).
- **Risks:** More complex structure raises risk of misalignment if editing by hand (response count, per-response section lengths, assign vector length).
- **Study notes:** Best reference for parsing multi-response packing order in IPC4 EQ-IIR blobs.

### `sources/multimedia/sof/tools/ctl/ipc4/eq_iir/pass.txt`
- **Purpose:** Explicit pass-through preset (disable EQ application per channel).
- **Important symbols/config:** 32-word blob, but assign vector is `[-1, -1]` (`4294967295,4294967295`), which means “not defined / unequalized” for both channels; still carries one flat response block.
- **Dependencies:** Runtime interpretation of assign sentinel `-1` from `sof_eq_iir_config`.
- **Integration role:** Safe runtime bypass option without removing the EQ component from topology.
- **Risks:** If assign values are changed from `-1` to `0` accidentally, processing turns on.
- **Study notes:** Key behavioral contrast with `flat.txt`: both neutral-sounding, but only `pass.txt` disables channel EQ mapping.

