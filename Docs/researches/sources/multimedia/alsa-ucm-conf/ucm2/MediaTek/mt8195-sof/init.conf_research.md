# Research: sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8195-sof/init.conf

Source group: `group-022966-ee3ef0b06fd7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8195-sof/init.conf`

**Purpose**
- Defines an ALSA UCM `BootSequence` for the MediaTek `mt8195-sof` profile.
- Applies initial mixer/control state at bring-up so key audio routes/clocks are preconfigured.

**Important symbols / configuration**
- `BootSequence [ ... ]`: ordered list of control writes executed during init.
- eTDM clock source setup:
  - `ETDM_IN1_Clock_Source = a1sys_a2sys`
  - `ETDM_OUT1_Clock_Source = a1sys_a2sys`
- mt6359-related input source:
  - `UL_SRC_MUX = DMIC` (uplink source mux selects digital mic path).
- AFE routing/switch enables (set to `1`):
  - `O048 I070`, `O049 I071`, `O072 I020`, `O073 I021`,
    `O036 I012`, `O037 I013`, `O034 I168`, `O035 I169`.

**Dependencies**
- ALSA UCM2 loader/parser support for `BootSequence` and `cset`.
- Kernel/SoF audio stack exposing these exact mixer control names.
- Platform topology/driver for MT8195 + mt6359 where these controls are valid.

**Integration role**
- Acts as early hardware-policy glue between UCM profile and codec/AFE controls.
- Ensures downstream verb/device enablement starts from a known routing/clock baseline.

**Risks / fragility**
- Control-name coupling is strict; any kernel/topology rename breaks init silently or partially.
- Hardcoded source (`DMIC`) may be wrong for boards using alternate uplink hardware.
- Forced switch enables can create unintended active paths if board variants differ.

**Study notes**
- Verify these `cset` names via `amixer controls` on target hardware.
- Cross-check with MT8195 SoF topology and machine driver to map `Oxxx Ixxx` endpoints to actual signal paths.
- Confirm whether this init is board-generic or should be split per board variant.

