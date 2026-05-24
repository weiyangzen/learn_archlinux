# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/sof-mt8365-evk/sof-mt8365-evk.conf

Source group: `group-023198-1777e52709e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/sof-mt8365-evk/sof-mt8365-evk.conf`

### Purpose
Top-level UCM2 config entry for the `sof-mt8365-evk` machine profile. It sets a few core device/channel constants and delegates most board initialization logic to a separate `init.conf`.

### Important symbols / configuration
- `Syntax 4`
  - Declares UCM syntax version expected by ALSA UCM parser.
- `Define` block:
  - `PlayDevN "16"`: playback PCM/control device index token.
  - `CapDevN "18"`: capture device index token.
  - `CapChanN "2"`: capture channel count token (stereo).
- `Include.init.File "/MediaTek/mt8365-evk/init.conf"`
  - Pulls in additional initialization/profile logic from a vendor/board-specific include.

### Dependencies
- ALSA UCM2 infrastructure (parser supporting `Syntax 4` and `Define`/`Include` semantics).
- Referenced include file must exist and be loadable:
  - `/MediaTek/mt8365-evk/init.conf` (within UCM search layout).
- Runtime correctness depends on kernel/ASoC/SOF exposing devices matching the hardcoded numbers.

### Integration role
Acts as a thin entrypoint/glue file in the UCM tree for this platform:
- Provides canonical variable definitions used by downstream included configs.
- Centralizes board-specific init via include rather than embedding full logic here.

### Risks / fragility
- Hardcoded device numbers (`16`, `18`) can break if card topology/device enumeration changes.
- Fixed `CapChanN "2"` may be wrong for mono/multichannel capture paths on variant hardware.
- Absolute-style include path can fail if packaging/layout differs across distros or install roots.
- Minimal file means behavior is opaque unless `init.conf` is inspected.

### Study notes
- Next file to inspect for actual behavior: `MediaTek/mt8365-evk/init.conf`.
- Verify where `PlayDevN`, `CapDevN`, `CapChanN` are consumed (verbs/devices/modifiers) to assess impact.
- Cross-check with runtime `aplay -l` / `arecord -l` mapping for this board profile.

