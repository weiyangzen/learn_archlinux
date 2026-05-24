# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/sof-mt8395-evk/sof-mt8395-evk.conf

Source group: `group-023200-d4031be89599`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/sof-mt8395-evk/sof-mt8395-evk.conf`

### Purpose
Top-level ALSA UCM2 profile entry for the MediaTek `sof-mt8395-evk` board. It declares the default `HiFi` use case and applies board boot-time mixer/routing initialization via `BootSequence`.

### Important symbols / configuration
- `Syntax 4`: UCM file format version expected by alsa-lib UCM parser.
- `SectionUseCase."HiFi"`:
  - `File "/MediaTek/sof-mt8395-evk/HiFi.conf"` delegates detailed playback/capture device definitions to the referenced file.
  - `Comment "Play high quality music"` is user-facing description.
- `BootSequence [ ... ]`: ordered `cset` control writes, including:
  - Output/input mux routing (`HP Mux`, `LOL Mux`, `MISO*_MUX`, `ADC_*_Mux`, `PGA_*_Mux`).
  - Digital link/routing toggles (`HDMI_OUT_MUX Connect`, `DPTX_OUT_MUX Disconnect`, multiple `Oxxx Ixxx Switch on` matrix switches).
  - Clock source selection (`ETDM_OUT3_Clock_Source a1sys_a2sys`).
  - Initial gain staging (`Lineout Volume 10`, `Headset Volume 2`, `PGA1/2/3 Volume 4`).

### Dependencies
- ALSA UCM runtime (alsa-lib) with UCM2 support.
- Kernel/ASoC machine + codec drivers exposing exact mixer control names used in `cset`.
- Referenced `HiFi.conf` file at `/MediaTek/sof-mt8395-evk/HiFi.conf` within UCM search tree.
- SOF/MediaTek audio topology consistent with these mux and matrix control IDs.

### Integration role
This file is the entry point for card bring-up defaults: when the `HiFi` verb is selected, UCM loads `HiFi.conf`, while `BootSequence` preconditions the codec/AFE signal graph so higher-level PCM/device mappings work predictably.

### Risks
- Control-name fragility: any driver/topology rename breaks `cset` commands.
- Hardcoded gains may cause low output or clipping/noise depending on hardware revision.
- Fixed routing assumptions (`HDMI` connect, `DPTX` disconnect) may not fit all use modes.
- Large matrix-switch enable set can unintentionally open paths (crosstalk/power impact) if topology changes.

### Study notes
- Next file to inspect: `.../MediaTek/sof-mt8395-evk/HiFi.conf` for actual devices/modifiers.
- Validate on target with `alsaucm` + `amixer scontrols/sget` to confirm every `cset` exists.
- Map `Oxxx Ixxx` switch pairs to topology graph to understand intended audio paths.

