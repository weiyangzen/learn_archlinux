# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt713-dmic/init.conf

Source group: `group-023100-3f079de78883`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt713-dmic/init.conf`

### Purpose
Defines RT713-DMIC codec initialization controls that are applied at boot-time in UCM2, ensuring the digital mic input path is selected and capture is enabled.

### Important symbols / configuration
- `BootSequence [ ... ]`: UCM2 init-time command list.
- `cset "name='rt713-dmic ADC 25 Mux' 'DMIC1'"`:
  - Routes ADC Mux control to `DMIC1` input.
- `cset "name='rt713-dmic FU1E Capture Switch' 1"`:
  - Enables capture switch (`1` = on) for the relevant function unit.

### Dependencies
- ALSA UCM2 parser/execution of `BootSequence`.
- Mixer control names exported by the RT713-DMIC kernel ASoC driver.
- `cset` support in ALSA control command path (typically via `alsactl`/UCM runtime).

### Integration role
This file is a codec-scoped init fragment used by RT713-DMIC UCM profiles. It prepares low-level capture state so higher-level verb/device profiles can assume a working DMIC capture route.

### Risks
- Hardcoded control names are brittle: driver/control renames break init silently or at runtime.
- Fixed route to `DMIC1` may be incorrect on platforms wired to other DMIC pins.
- Enabling capture unconditionally can conflict with platform-specific power/noise policies.

### Study notes
- Verify these control names against live `amixer controls` on target hardware.
- Check where this `init.conf` is included from codec verb/device configs to understand invocation timing.
- Compare with other Realtek UCM codec init files to see if platform overrides or conditional routing patterns exist.

