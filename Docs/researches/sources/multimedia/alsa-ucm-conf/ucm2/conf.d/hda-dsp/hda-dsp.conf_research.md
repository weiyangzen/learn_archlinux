# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/hda-dsp/hda-dsp.conf

Source group: `group-023161-7c70bf2c5ef5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/hda-dsp/hda-dsp.conf`

### Purpose
Top-level ALSA UCM2 profile entry for Intel CAVS platforms in HDA+DMIC mode.  
It declares a `HiFi` use case and baseline mixer/control defaults needed to bring up routing.

### Important symbols / configuration
- `Syntax 3`
  - Uses UCM syntax version 3 semantics.
- `SectionUseCase."HiFi"`
  - `File "/Intel/hda-dsp/HiFi.conf"`: delegates detailed HiFi behavior to a separate include file.
  - `Comment "Play HiFi quality Music"`: human-readable use case label.
- `SectionDefaults [...]`
  - Initializes ALSA controls via `cset`:
    - `Master Playback Switch` -> `1` (enable master playback path)
    - `codec0_out mo media0_in mi Switch` -> `1`
    - `media0_out mo codec0_in mi Switch` -> `1`
    - `mch_cap_out mo mch_cap_in mi Switch` -> `1`
  - These appear to pre-enable key HDA/codec/media/capture interconnect switches.

### Dependencies
- External UCM include: `/Intel/hda-dsp/HiFi.conf` must exist and be valid.
- ALSA control names must exactly match kernel/driver-exposed controls for the target hardware.
- Requires UCM2 loader behavior compatible with `Syntax 3`.

### Integration role
Acts as the device/use-case entrypoint under `ucm2/conf.d/hda-dsp/`, with minimal policy:
- exposes the `HiFi` scenario to user-space audio stacks,
- applies safe defaults early,
- hands off detailed route/device setup to `HiFi.conf`.

### Risks
- Hard-coded control names are brittle across kernel/firmware/codec variations; missing controls can cause partial init or failures.
- Defaults force switches on globally; may conflict with power-saving or board-specific routing expectations.
- Only one use case (`HiFi`) is declared here, so non-HiFi scenarios depend on other files/profiles.

### Study notes
- Cross-read `/Intel/hda-dsp/HiFi.conf` next to map actual playback/capture devices and modifiers.
- Verify whether these control names are common Intel CAVS topology controls or board-specific aliases.
- Check UCM loader logs (`alsaucm`, PipeWire/WirePlumber logs) to confirm `SectionDefaults` applies cleanly on target hardware.

