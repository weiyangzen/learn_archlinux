# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt721/init.conf

Source group: `group-023103-5bfa81139d1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt721/init.conf`

### Purpose
Defines RT721 SDCA codec initialization mixer controls for UCM2 `BootSequence`, mainly setting default mux routing and gain/volume levels at boot.

### Important symbols / configuration
- `BootSequence [ ... ]`: ordered list of `cset` commands applied during UCM init.
- Digital mic routing:
  - `rt721 ADC 07 R/L Mux` set to `DMIC1 FE/RE`
  - `rt721 ADC 10 R/L Mux` set to `DMIC2 FE/RE`
- Analog/other input select:
  - `rt721 ADC 09 Mux` set to `MIC2`
- Capture/playback defaults:
  - `rt721 FU1E Capture Volume` = `63`
  - `rt721 FU0F Capture Volume` = `63`
  - `rt721 FU06 Playback Volume` = `87`
  - `rt721 FU05 Playback Volume` = `87`
  - `rt721 FU33 Boost Volume` = `1`

### Dependencies
- ALSA UCM2 parser/executor (supports `BootSequence` and `cset` syntax).
- Kernel codec driver exposing these exact mixer control names for RT721 SDCA.
- Correct control enum values (for muxes) and valid numeric ranges (for FU* controls).

### Integration role
- Acts as baseline hardware bring-up for the RT721 codec profile under `ucm2/codecs/rt721`.
- Provides deterministic initial signal path and gain staging before higher-level verb/device-specific UCM sections apply additional settings.

### Risks
- Control name mismatch vs driver version can cause init failures or silently skipped settings.
- Hardcoded numeric levels may be too loud/quiet on some platforms, affecting capture quality or playback headroom.
- Fixed DMIC/MIC routing may not match board wiring variants, causing missing input channels.

### Study notes
- Verify these controls at runtime with `amixer -c <card>` to confirm presence and accepted ranges.
- Compare with board-specific UCM verb/device files to see if later sections override these defaults.
- Audit FU* IDs (`FU1E`, `FU06`, etc.) against RT721 topology docs/driver mappings when debugging audio path issues.

