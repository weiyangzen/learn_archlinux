# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/acp5x/Valve-Jupiter-1.conf

Source group: `group-023129-a2cf22efc122`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/acp5x/Valve-Jupiter-1.conf`

### Purpose
UCM2 profile selector and initialization for AMD ACP5x audio on Valve handhelds, with hardware-gated paths for `Jupiter` (Steam Deck LCD) and `Galileo` (Steam Deck OLED). It defines default `HiFi` use case wiring and boot-time mixer initialization.

### Important symbols / configuration
- `Syntax 6`: UCM syntax version requirement.
- `DefineMacro.CtlRemapMonoToStereoVolSw`: helper macro to remap two mono ALSA controls into one stereo virtual control via `LibraryConfig.remap.Config`.
  - Args: `Type`, `Stereo`, `MonoL`, `MonoR`.
- `If.jupiter`:
  - DMI match: `"Jupiter"` vs `${sys:devices/virtual/dmi/id/product_name}`.
  - `SectionUseCase."HiFi"` -> `/AMD/acp5x/HiFi.conf`.
  - `BootSequence`: sets key playback/capture gains (`Digital Playback Volume`, analog/digital PCM L/R, `Headphone Volume`, `Mic Volume`, `Frontend PGA Volume`).
  - Includes: `/lib/card-init.conf`, `/lib/ctl-remap.conf`.
- `If.galileo`:
  - DMI match: `"Galileo"`.
  - `SectionUseCase."HiFi"` uses `If.upstream` with `ControlExists "Left Analog PCM Volume"`:
    - `True.File "HiFi-upstream.conf"`
    - `False.File "HiFi.conf"`
  - Same `BootSequence` and includes as Jupiter branch.

### Dependencies
- External UCM files:
  - `/AMD/acp5x/HiFi.conf`
  - local `HiFi.conf`, `HiFi-upstream.conf`
  - `/lib/card-init.conf`, `/lib/ctl-remap.conf`
- Runtime system data: DMI product name sysfs node.
- ALSA controls expected by `cset` commands (names must exist for target codec path).

### Integration role
Acts as the board-specific entrypoint under ACP5x UCM, selecting the proper `HiFi` topology and applying sane default mixer state at boot. The `ControlExists` probe in `galileo` provides compatibility across kernel/audio-stack variants.

### Risks / edge cases
- Hardcoded DMI strings (`Jupiter`/`Galileo`) can fail on renamed/forked firmware identifiers.
- BootSequence depends on exact control names and value scales; control renames or range changes can break init or produce bad gain staging.
- The macro is defined here but only useful if referenced by included remap logic; drift between macro expectations and remap consumers is a maintenance risk.
- Relative vs absolute `HiFi*.conf` paths differ between branches; packaging/layout mistakes can cause missing-profile failures.

### Study notes
- Compare this file with sibling ACP5x board configs to see reuse patterns for `BootSequence`.
- Verify value semantics (`17`, `870`, `252`, etc.) against codec TLV ranges to understand headroom/noise tradeoffs.
- Track where `CtlRemapMonoToStereoVolSw` is invoked (likely via included remap config) to map full control virtualization flow.

