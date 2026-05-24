# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt711/init.conf

Source group: `group-023095-96d9f2bcde82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt711/init.conf`

### Purpose
Defines RT711 codec initialization mixer settings applied at boot via UCM `BootSequence`, establishing default playback/capture gain, capture path selection, and mic-related enablement.

### Important symbols / configuration
- `BootSequence [ ... ]`: Ordered ALSA control writes executed during device/profile init.
- `cset "name='rt711 DAC Surr Playback Volume' 87"`: Sets surround playback DAC volume default.
- `cset "name='rt711 ADC 08 Capture Volume' 63"`: Sets ADC capture gain for one capture path.
- `cset "name='rt711 ADC 23 Mux' 'MIC2'"`: Routes ADC input mux to `MIC2`.
- `cset "name='rt711 ADC 08 Capture Switch' 1"`: Enables capture switch for ADC 08 path.
- `cset "name='rt711 AMIC Volume' 1"`: Sets analog mic volume/level to a low nonzero default.

### Dependencies
- ALSA UCM2 framework parsing `init.conf`.
- Existing mixer controls exposed by RT711 kernel codec driver with exact control names.
- Typical runtime tool path is ALSA control setting (`cset` semantics from amixer/alsa-lib control interface).

### Integration role
This file is codec-scoped baseline policy in `ucm2/codecs/rt711/`, likely consumed by higher-level card/machine UCM profiles to ensure sane hardware defaults before use-case-specific routing.

### Risks / gotchas
- Control-name fragility: exact string mismatches break initialization silently or partially.
- Fixed gain values may be hardware/board dependent; can cause clipping, low input level, or user-visible volume jumps.
- Hardcoded mux to `MIC2` may be wrong for boards wired differently.
- Ordering matters; changing sequence can alter effective path state.

### Study notes
- Verify corresponding control presence with `amixer -c <card> scontrols`.
- Cross-check with RT711 use-case/profile files to see whether later verbs override these defaults.
- For debugging, compare boot-time ALSA state dumps before/after UCM init to confirm each `cset` application.

