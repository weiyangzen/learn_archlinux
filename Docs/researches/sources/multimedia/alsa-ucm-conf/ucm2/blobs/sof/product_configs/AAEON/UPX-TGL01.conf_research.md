# Research: sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/product_configs/AAEON/UPX-TGL01.conf

Source group: `group-023062-7221100f5264`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/blobs/sof/product_configs/AAEON/UPX-TGL01.conf`

### Purpose
Template-style product config snippet for SOF UCM on AAEON UPX-TGL01, documenting how to override post-mixer DSP processing blobs (IIR, FIR, DRC) for speaker and headphone paths.

### Important symbols / configuration
- Commented `Define.*Blob` keys:
  - `Define.PostMixerAnalogPlaybackSpeakerIirBlob`
  - `Define.PostMixerAnalogPlaybackSpeakerFirBlob`
  - `Define.PostMixerAnalogPlaybackSpeakerDrcBlob`
  - `Define.PostMixerAnalogPlaybackHeadphoneIirBlob`
  - `Define.PostMixerAnalogPlaybackHeadphoneFirBlob`
  - `Define.PostMixerAnalogPlaybackHeadphoneDrcBlob`
- Example values point to IPC4 blob assets under:
  - `/usr/share/alsa/ucm2/blobs/sof/ipc4/eq_iir/pass.bin`
  - `/usr/share/alsa/ucm2/blobs/sof/ipc4/eq_fir/pass.bin`
  - `/usr/share/alsa/ucm2/blobs/sof/ipc4/drc/passthrough.bin`
- Current state: all lines are commented out, so no active override is applied from this file.

### Dependencies
- ALSA UCM2 parser/support for `Define.*` variables.
- SOF firmware/topology behavior that consumes these variable-driven blob paths.
- Presence of matching blob files on disk and compatibility with the firmware IPC generation (notably IPC4 in examples).

### Integration role
Acts as a board/product-specific customization hook within `ucm2/blobs/sof/product_configs`, likely included by higher-level UCM profiles to tune output processing without changing shared base configs.

### Risks
- IPC mismatch risk (explicitly noted in file): using IPC3 blobs with IPC4 pipeline (or vice versa) can break or degrade audio.
- Missing/incorrect blob paths can cause runtime config failures or silent fallback behavior.
- Enabling pass-through blobs broadly may disable intended acoustic tuning/protection (quality/safety implications depending on platform policy).

### Study notes
- This file is currently instructional rather than operational.
- To verify real effect, trace where `UPX-TGL01.conf` is included and inspect resolved UCM variables at runtime.
- If activating overrides, validate both speaker/headphone chains and confirm blob format/version alignment with deployed SOF stack.

