# Research: sources/multimedia/sof/tools/ctl/ipc3/eq_iir/highpass_30hz_0db_48khz.txt

Source group: `group-026141-7410bf0415e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/multimedia/sof/tools/ctl/ipc3/eq_iir/bandpass.txt](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/tools/ctl/ipc3/eq_iir/bandpass.txt)
- Purpose: IPC3 EQ-IIR preset for a 2-channel band-pass response.
- Important symbols/configuration: `cmd=3` (`SOF_CTRL_CMD_BINARY`), magic `0x00464F53` (`SOF`), ABI `3.29.1`, `channels_in_config=2`, `number_of_responses=1`, assign map `0/0`, response has `2` biquads in series.
- Dependencies: Parsed as CSV `uint32_t` by `sof-ctl` (`tools/ctl/ctl.c`), payload format from `struct sof_eq_iir_config` in `src/include/user/eq.h`, consumed by EQ IIR runtime in `src/audio/eq_iir/`.
- Integration role: Matches topology preset `topology1/m4/eq_iir_coef_bandpass.m4`; usable as a canned control blob for EQIIR controls.
- Risks: Manual edits can break section sizing/offset math; coefficients are fixed-point (`Q2.30`, `Q2.14`) so decimal mistakes are catastrophic.
- Study notes: Treat as generated artifact (from tune scripts), not hand-authored DSP math.

### [sources/multimedia/sof/tools/ctl/ipc3/eq_iir/bassboost.txt](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/tools/ctl/ipc3/eq_iir/bassboost.txt)
- Purpose: IPC3 2-channel bass-boost EQ preset.
- Important symbols/configuration: Same container/header pattern as `bandpass`; one response mapped to both channels; response uses `2` biquads in series.
- Dependencies: Same `sof-ctl` CSV loader + `user/eq.h` schema + `eq_iir` runtime parser path.
- Integration role: Mirrors `topology1/m4/eq_iir_coef_bassboost.m4` bytes.
- Risks: Hard-coded for this preset/sample-rate design intent; wrong deployment context can produce audible tonal imbalance.
- Study notes: Best validated by regenerating from tuning scripts and comparing full word sequence.

### [sources/multimedia/sof/tools/ctl/ipc3/eq_iir/bundle.txt](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/tools/ctl/ipc3/eq_iir/bundle.txt)
- Purpose: Multi-response “bundle” blob for IPC3 EQ switching from one control payload.
- Important symbols/configuration: `channels_in_config=2`, `number_of_responses=5`, assign map `2/2`; response section counts are `1,3,2,2,1`.
- Dependencies: Same IPC3 TLV+ABI+`sof_eq_iir_config` stack; runtime lookup uses assign indices and per-response headers.
- Integration role: Matches comment/order in `topology1/m4/eq_iir_bundle.m4` (flat/loud/bass/band/high), enabling response selection without replacing blob format.
- Risks: Index semantics are easy to misread (`2/2` means third response); response reorder without assign updates causes wrong EQ.
- Study notes: This is the key file for understanding multi-response packing and response table walking.

### [sources/multimedia/sof/tools/ctl/ipc3/eq_iir/flat.txt](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/tools/ctl/ipc3/eq_iir/flat.txt)
- Purpose: Near-identity EQ preset (baseline/no tonal shaping intent).
- Important symbols/configuration: `channels_in_config=2`, `number_of_responses=1`, assign `0/0`, single-section response with mostly zero coefficients except neutral section terms.
- Dependencies: Standard IPC3 EQ-IIR config schema and EQ runtime init path.
- Integration role: Matches `topology1/m4/eq_iir_coef_flat.m4`; common default/safe profile.
- Risks: “Flat” is not identical to explicit bypass behavior (`pass.txt`); still engages EQ processing path.
- Study notes: Useful control case when comparing audible impact or CPU path vs other presets.

### [sources/multimedia/sof/tools/ctl/ipc3/eq_iir/highpass_20hz_0db_48khz.txt](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/tools/ctl/ipc3/eq_iir/highpass_20hz_0db_48khz.txt)
- Purpose: 20 Hz, 0 dB, 48 kHz high-pass preset.
- Important symbols/configuration: 2-channel, 1 response, assign `0/0`, single biquad section.
- Dependencies: Same IPC3 EQ-IIR schema/tooling chain.
- Integration role: Matches `topology1/m4/eq_iir_coef_highpass_20hz_0db_48khz.m4`.
- Risks: Frequency target assumes 48 kHz design context; reusing at other rates shifts effective cutoff.
- Study notes: Compare with 30/40/50 Hz files to see coefficient progression for cutoff tuning.

### [sources/multimedia/sof/tools/ctl/ipc3/eq_iir/highpass_30hz_0db_48khz.txt](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/tools/ctl/ipc3/eq_iir/highpass_30hz_0db_48khz.txt)
- Purpose: 30 Hz high-pass variant at 48 kHz.
- Important symbols/configuration: Same structure as 20 Hz file; only biquad words differ.
- Dependencies: Same parser/format/runtime path.
- Integration role: Mirrors `eq_iir_coef_highpass_30hz_0db_48khz.m4`.
- Risks: Decimal-word edits can silently create unstable/incorrect IIR behavior.
- Study notes: Good reference for minimum-delta preset diffs inside identical container metadata.

### [sources/multimedia/sof/tools/ctl/ipc3/eq_iir/highpass_40hz_0db_48khz.txt](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/tools/ctl/ipc3/eq_iir/highpass_40hz_0db_48khz.txt)
- Purpose: 40 Hz high-pass variant at 48 kHz.
- Important symbols/configuration: 2-channel/1-response/single-biquad layout; coefficient set differs from 20/30/50 Hz variants.
- Dependencies: Same `sof-ctl` CSV ingestion and EQ-IIR firmware structures.
- Integration role: Matches `eq_iir_coef_highpass_40hz_0db_48khz.m4`.
- Risks: Mislabeling or swapping with nearby files is easy due near-identical headers.
- Study notes: Verify by filename + coefficient checksum, not by header fields.

### [sources/multimedia/sof/tools/ctl/ipc3/eq_iir/highpass_50hz_0db_48khz.txt](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/tools/ctl/ipc3/eq_iir/highpass_50hz_0db_48khz.txt)
- Purpose: 50 Hz high-pass variant at 48 kHz.
- Important symbols/configuration: Same one-response, one-biquad container; unique coefficient tuple for 50 Hz cutoff.
- Dependencies: Same IPC3 EQ-IIR control data path.
- Integration role: Matches `eq_iir_coef_highpass_50hz_0db_48khz.m4`; also appears as the “high” response in `bundle.txt`.
- Risks: Applying this where low-frequency content is desired can audibly thin output.
- Study notes: Useful as a DC/rumble reduction preset when paired with correct sample rate.

### [sources/multimedia/sof/tools/ctl/ipc3/eq_iir/loudness.txt](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/tools/ctl/ipc3/eq_iir/loudness.txt)
- Purpose: Loudness-effect preset with more complex shaping than single/dual-biquad files.
- Important symbols/configuration: `channels_in_config=4`, `number_of_responses=2`, assign map `1/1/1/1` (all channels use second response), response section counts `1` then `3`.
- Dependencies: Same container/schema/runtime; assign semantics rely on `int32_t` response indices (`-1` means bypass).
- Integration role: Matches `topology1/m4/eq_iir_coef_loudness.m4`; uses extra response slots for profile composition.
- Risks: First response exists but is not selected by current assign map; downstream users may misinterpret this as dead data or wrong indexing.
- Study notes: Good example of multi-response blob where assignment does not start at response 0.

### [sources/multimedia/sof/tools/ctl/ipc3/eq_iir/pass.txt](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/tools/ctl/ipc3/eq_iir/pass.txt)
- Purpose: Explicit pass-through/bypass preset.
- Important symbols/configuration: `channels_in_config=2`, assign map `-1/-1` (encoded as `4294967295`), one placeholder response still present in payload.
- Dependencies: Bypass behavior depends on `eq_iir_init_coef()` handling negative assign values in `src/audio/eq_iir/eq_iir_generic.c`.
- Integration role: Mirrors `topology1/m4/eq_iir_coef_pass.m4`; intended for “no EQ” operation while retaining valid blob shape.
- Risks: Easy to confuse with `flat.txt`; `pass` bypasses channel EQ selection, while `flat` configures a neutral filter response.
- Study notes: This file is the clearest demonstration of assign-map control over runtime bypass.

