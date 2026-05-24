# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/avs_rt5514/Google-Eve-1.0.conf

Source group: `group-023142-ca41b8acc4e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/avs_rt5514/Google-Eve-1.0.conf`

### Purpose
Top-level ALSA UCM2 profile entry for the `Google-Eve-1.0` machine variant under `avs_rt5514`. It selects a `HiFi` use case config file and applies boot-time mixer defaults for capture gain.

### Important symbols / configuration
- `Syntax 6`
  - Declares UCM syntax version expected by parser.
- `SectionUseCase."HiFi"`
  - `File "/Intel/avs/avs_rt5514/Google-Eve-1.0-HiFi.conf"`: delegates detailed HiFi routing/setup to that file.
  - `Comment "Play HiFi quality Music"`: human-readable use case description.
- `BootSequence [...]`
  - `cset "name='ADC1 Capture Volume' 55"`
  - `cset "name='ADC2 Capture Volume' 55"`
  - Sets initial capture volumes for two ADC controls at boot/profile init.

### Dependencies
- ALSA UCM2 loader with support for syntax version 6.
- Referenced include file: `/Intel/avs/avs_rt5514/Google-Eve-1.0-HiFi.conf`.
- Kernel/driver-exposed mixer controls named exactly:
  - `ADC1 Capture Volume`
  - `ADC2 Capture Volume`

### Integration role
Acts as an entry-point profile stub: minimal policy at this layer, with most audio-path logic expected in the referenced `HiFi` file. BootSequence ensures predictable microphone/capture baseline before use case activation.

### Risks
- Hardcoded control names may fail silently or error on hardware/driver naming changes.
- Fixed gain value `55` may be too high/low depending on hardware calibration, affecting noise floor or clipping risk.
- If referenced `HiFi` file is missing/mismatched, use case selection breaks.

### Study notes
- Inspect `Google-Eve-1.0-HiFi.conf` next to understand actual playback/capture paths, device verbs, and PCM mappings.
- Verify whether `BootSequence` runs once at card init or per profile load in target runtime behavior.
- Cross-check mixer value range for ADC controls to interpret what `55` means in dB/step terms.

