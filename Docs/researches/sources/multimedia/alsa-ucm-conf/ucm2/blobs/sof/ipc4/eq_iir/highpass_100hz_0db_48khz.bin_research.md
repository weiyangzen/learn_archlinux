# Research: sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/ipc4/eq_iir/highpass_100hz_0db_48khz.bin

Source group: `group-023060-8fb9527952a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/ipc4/eq_iir/README.md](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/ipc4/eq_iir/README.md)
- Purpose: Documents how these IPC4 IIR EQ blobs were generated.
- Important symbols/configuration: Mentions `SOF` source and `tools/tune/eq/example_iir_eq.m`; build command is `octave --no-window-system example_iir_eq.m`.
- Dependencies: GNU Octave and SOF project tooling/scripts.
- Integration role: Provenance file for maintainers; explains regeneration path for binary tuning assets.
- Risks: No version pinning for SOF commit/tool revision, so regenerated blobs may drift over time.
- Study notes: Treat this as generation metadata, not runtime config.

### FILE: [sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/ipc4/eq_iir/highpass_100hz_0db_48khz.bin](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/ipc4/eq_iir/highpass_100hz_0db_48khz.bin)
- Purpose: Prebuilt SOF IPC4 IIR EQ blob for a 100 Hz high-pass at 48 kHz (0 dB nominal gain).
- Important symbols/configuration: 128-byte blob; starts with `SOF4` marker; filename encodes filter intent (`highpass_100hz_0db_48khz`).
- Dependencies: SOF IPC4 DSP pipeline and ALSA UCM variable wiring.
- Integration role: Default speaker IIR in [`dsp.conf`](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/Intel/sof-hda-dsp/dsp.conf:113) via `PostMixerAnalogPlaybackSpeakerIirBlob`.
- Risks: Binary-only coefficients reduce auditability; wrong sample-rate/topology assumptions can cause tonal or stability issues.
- Study notes: This is the only high-pass variant enabled by default in current repo config.

### FILE: [sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/ipc4/eq_iir/highpass_20hz_0db_48khz.bin](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/ipc4/eq_iir/highpass_20hz_0db_48khz.bin)
- Purpose: Alternative IPC4 IIR EQ blob for a gentler 20 Hz high-pass at 48 kHz.
- Important symbols/configuration: Same 128-byte `SOF4`-framed structure as sibling blobs; filename encodes cutoff/gain/sample rate.
- Dependencies: Same SOF IPC4 + ALSA UCM blob-loading path as other EQ blobs.
- Integration role: Present as selectable asset; no direct active reference found in default `dsp.conf`.
- Risks: Easy to misapply if platform expects stronger low-frequency protection; behavior is opaque without coefficient decode.
- Study notes: Candidate for board/vendor override through product/user config defines.

### FILE: [sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/ipc4/eq_iir/highpass_50hz_0db_48khz.bin](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/ipc4/eq_iir/highpass_50hz_0db_48khz.bin)
- Purpose: Alternative IPC4 IIR EQ blob for 50 Hz high-pass at 48 kHz.
- Important symbols/configuration: 128-byte `SOF4` blob; naming convention mirrors other cutoff presets.
- Dependencies: Consumed through same UCM/SOF IPC4 blob mechanism.
- Integration role: Staged tuning option; not referenced by default playback defines.
- Risks: If swapped without acoustic validation, could change bass response/protection tradeoff unexpectedly.
- Study notes: Sits between 20 Hz and 100 Hz presets for likely platform-specific tuning.

### FILE: [sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/ipc4/eq_iir/pass.bin](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/ipc4/eq_iir/pass.bin)
- Purpose: IPC4 IIR “bypass/pass-through” blob (no intentional EQ shaping).
- Important symbols/configuration: Same 128-byte `SOF4` framing; internal bytes differ from high-pass presets and appear to encode neutral filter state.
- Dependencies: Used by ALSA UCM controls that load IIR byte blobs into SOF pipeline widgets.
- Integration role: Default headphone IIR in [`dsp.conf`](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/Intel/sof-hda-dsp/dsp.conf:116); also shown in commented product override example [`UPX-TGL01.conf`](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/product_configs/AAEON/UPX-TGL01.conf:5).
- Risks: “Pass” naming can hide residual processing if format semantics change; still requires IPC-version-correct pathing.
- Study notes: Useful safe baseline for debugging other post-mixer processing stages.

