# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt711-sdca/init.conf

Source group: `group-023096-064b211756cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt711-sdca/init.conf`

**Purpose**
- Defines RT711-SDCA codec initialization controls for ALSA UCM2.
- `BootSequence` applies mixer/control defaults at profile startup.

**Important symbols / configuration**
- `BootSequence [ ... ]`: ordered list of ALSA control writes.
- `cset "name='rt711 FU05 Playback Volume' 87"`: sets playback gain level.
- `cset "name='rt711 ADC 22 Mux' 'MIC2'"`: routes ADC input to `MIC2`.
- `cset "name='rt711 FU0F Capture Volume' 57"`: sets capture gain level.
- `cset "name='rt711 FU0F Capture Switch' 1"`: enables capture path.

**Dependencies**
- ALSA UCM2 parser and `alsa-ucm-conf` profile loading.
- Matching kernel/SoC audio driver exposing these exact control names.
- RT711-SDCA hardware topology where FU/ADC controls exist.

**Integration role**
- Codec-scoped init fragment under `ucm2/codecs/rt711-sdca/`.
- Likely consumed by higher-level card/use-case configs to establish sane defaults before normal playback/capture use cases are activated.

**Risks / fragility**
- Hardcoded numeric gains (`87`, `57`) may be too loud/quiet across devices or firmware revisions.
- Exact control-name coupling is brittle; driver renames or topology changes will break initialization silently or at load time.
- Forced `MIC2` mux selection may be wrong for boards wired to different mic pins.

**Study notes**
- FU IDs (`FU05`, `FU0F`) indicate feature-unit controls in codec topology; verify mapping in driver/topology docs when debugging.
- Confirm runtime effect with `amixer`/`alsactl` dumps on target hardware.
- Compare with sibling codec init files to identify common patterns vs RT711-specific overrides.

