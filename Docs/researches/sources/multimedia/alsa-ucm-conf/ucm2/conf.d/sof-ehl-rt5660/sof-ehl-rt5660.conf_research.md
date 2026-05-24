# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/sof-ehl-rt5660/sof-ehl-rt5660.conf

Source group: `group-023191-57bb863243c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/sof-ehl-rt5660/sof-ehl-rt5660.conf`

### Purpose
Top-level ALSA UCM2 profile entry for Intel Elkhart Lake + RT5660 (I2S mode).  
It declares syntax version, exposes a `HiFi` use case, and applies baseline mixer defaults.

### Important symbols / configuration
- `Syntax 3`
  - Uses UCM syntax v3 semantics; parser compatibility depends on ALSA UCM2 support.
- `SectionUseCase."HiFi"`
  - `File "/Intel/sof-ehl-rt5660/HiFi.conf"`: delegates detailed HiFi routing/policy to that file.
  - `Comment "Play and record HiFi quality Music"`: user-facing description.
- `SectionDefaults [ ... ]`
  - Series of `cset` controls enabling playback/capture paths by default:
    - DAC mix enables: `DAC1 MIXL/R DAC1 Switch`, `Stereo DAC MIXL/R ...`
    - Output path: `LOUT MIX DAC Switch`
    - Capture path: `RECMIXL/R BST2 Switch`

### Dependencies
- External UCM file: `/Intel/sof-ehl-rt5660/HiFi.conf`.
- Kernel/ASoC codec controls must exist with exact control names (RT5660 + SOF machine driver).
- ALSA userspace stack that loads UCM2 profiles (`alsa-lib`, policy layer like PipeWire/PulseAudio).

### Integration role
Acts as the entry profile for this machine/codec combination.  
Higher-level audio services select `HiFi`; this file ensures critical mixer switches are pre-enabled so routed paths in `HiFi.conf` actually pass signal.

### Risks / fragility
- Control-name brittleness: any driver/control rename breaks `cset` application silently or at init.
- Always-on defaults may conflict with board variants, power goals, or alternate routing expectations.
- Single use case (`HiFi`) limits flexibility if headset/speaker/DMIC variants require separate policy.

### Study notes
- Cross-check with `HiFi.conf` for full graph: device sections, verbs, PCM mappings, jack behavior.
- Verify these `cset` controls against runtime `amixer controls` on target hardware.
- Compare with neighboring SOF platform UCMs to see common default-route patterns vs board-specific overrides.

