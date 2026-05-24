# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/mt8391-evk/mt8391-evk.conf

Source group: `group-023172-eb5b6e1d184b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/mt8391-evk/mt8391-evk.conf`

### Purpose
Top-level ALSA UCM2 board profile entry for the `mt8391-evk` platform. It declares a few board-specific defaults and then delegates full initialization details to an included `init.conf`.

### Important Symbols / Configuration
- `Syntax 4`
  - Declares UCM syntax version; parser behavior depends on this.
- `Define` block:
  - `PlayDevN "0"`: default playback PCM/device index.
  - `CapDevN "4"`: default capture PCM/device index.
  - `CapChanN "1"`: capture channel count default (mono).
- `Include.init.File "/MediaTek/mt8391-evk/init.conf"`
  - Pulls in the main initialization/use-case graph from vendor path.

### Dependencies
- Hard dependency on ALSA UCM2 runtime/parser supporting syntax version 4.
- Hard dependency on included file path:
  - `/MediaTek/mt8391-evk/init.conf` (within UCM search roots/package layout).
- Indirect dependency on kernel ASoC card/device numbering matching `PlayDevN`/`CapDevN`.

### Integration Role
Acts as the board entrypoint config in `ucm2/conf.d/...`, providing minimal device-number constants and linking to the fuller MediaTek init profile. Other UCM fragments likely reference these `Define` values.

### Risks
- Device index drift (`0`/`4`) across kernel/DT/audio-card changes can silently route to wrong/nonexistent devices.
- `CapChanN "1"` may conflict with hardware/apps expecting stereo capture.
- Include path mismatch or packaging/layout changes will break profile loading.

### Study Notes
- Verify where `PlayDevN`, `CapDevN`, `CapChanN` are consumed in included files.
- Check installed UCM tree to confirm `MediaTek/mt8391-evk/init.conf` exists at runtime.
- Cross-check with actual ALSA card/PCM enumeration on target (`aplay -l`, `arecord -l`) when validating this profile.

