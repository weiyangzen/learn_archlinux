# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/mt8395-evk/mt8395-evk.conf

Source group: `group-023173-d7474845e759`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/mt8395-evk/mt8395-evk.conf`

### Purpose
Top-level ALSA UCM2 machine profile entry for the MediaTek `mt8395-evk` board.  
It defines:
- a `HiFi` use case mapping to a separate scenario file
- a board boot-time mixer/routing initialization sequence (`BootSequence`)

### Important symbols / configuration
- `Syntax 4`: Uses UCM syntax version 4.
- `SectionUseCase."HiFi"`:
  - `File "/MediaTek/mt8395-evk/HiFi.conf"`
  - `Comment "Play high quality music"`
- `BootSequence [ ... ]`: Large list of `cset` mixer control writes, including:
  - Output/input mux setup (`HP Mux`, `LOL Mux`, `HDMI_OUT_MUX`, `DPTX_OUT_MUX`, `MULTI_IN1_MUX`)
  - ADC/PGA input path selection (`ADC_*_Mux`, `PGA_*_Mux`)
  - Volume defaults (`Lineout Volume 10`, `Headset Volume 2`, `PGA1/2/3 Volume 4`)
  - Many internal switch matrix routes (`Oxxx Ixxx Switch on`), likely SoC audio interconnect paths.

### Dependencies
- ALSA UCM2 loader/parser supporting Syntax 4.
- Existence of referenced scenario file: `/MediaTek/mt8395-evk/HiFi.conf` within UCM search roots.
- Kernel/ASoC machine driver exposing mixer controls with exact control names used by `cset`.

### Integration role
This file is the board-specific entry point that seeds baseline routing/state before specific use-case operations.  
It bridges generic UCM behavior and MT8395 EVK hardware control naming, so higher-level audio policy can select `HiFi` reliably.

### Risks
- Control-name fragility: any kernel control rename breaks initialization.
- Hardcoded gains/muxes may be unsafe/suboptimal across board revisions.
- Enabling many matrix switches by default can increase unintended signal paths/noise or complicate debugging.
- HDMI/DP mux defaults (`HDMI connect`, `DPTX disconnect`) may conflict with alternate display-audio expectations.

### Study notes
- Next file to inspect for behavior completeness: `HiFi.conf` (actual playback/capture verbs/devices).
- Validate each `cset` against `amixer controls` on target hardware to catch drift.
- Map `Oxxx Ixxx` switches to documented MT8395 audio fabric blocks for maintainability/debugging.

