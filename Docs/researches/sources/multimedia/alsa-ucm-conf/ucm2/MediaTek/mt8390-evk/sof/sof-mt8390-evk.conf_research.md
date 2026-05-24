# Research: sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8390-evk/sof/sof-mt8390-evk.conf

Source group: `group-022975-b5de4b9ec117`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8390-evk/sof/sof-mt8390-evk.conf`

### Purpose
Top-level UCM2 profile stub for the MediaTek `mt8390-evk` SOF setup. It declares a few device/channel constants and then defers initialization details to a separate `init.conf`.

### Important symbols / configuration
- `Syntax 4`
  - Declares UCM syntax version expected by the parser.
- `Define { ... }`
  - `PlayDevN "16"`: playback device number constant.
  - `CapDevN "18"`: capture device number constant.
  - `CapChanN "2"`: capture channel count constant (likely stereo).
- `Include.init.File "/MediaTek/mt8390-evk/init.conf"`
  - Pulls in the main initialization logic from another file.

### Dependencies
- Hard dependency on `ucm2/MediaTek/mt8390-evk/init.conf` existing and being valid.
- Depends on ALSA UCM2 runtime supporting `Syntax 4`.
- Implicitly depends on card topology/control naming in included files matching these defined device numbers.

### Integration role
- Acts as an entry/dispatch config: sets shared constants used by downstream UCM fragments and centralizes initialization via include.
- Likely part of card/profile selection for the `sof-mt8390-evk` target in the `alsa-ucm-conf` tree.

### Risks
- Device IDs (`16`, `18`) are board/topology-specific; mismatch with kernel/SOF topology can break playback/capture routing.
- `CapChanN "2"` may be incorrect for hardware variants with different mic/channel setups.
- Absolute-style include path must resolve correctly in UCM path resolution; packaging/path changes could break load.

### Study notes
- Next file to inspect for real behavior: `MediaTek/mt8390-evk/init.conf` (controls, verbs, devices, sequences).
- Verify where `PlayDevN`, `CapDevN`, `CapChanN` are referenced to confirm actual PCM mappings and whether they are template parameters reused across sections.

