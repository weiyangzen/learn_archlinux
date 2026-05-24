# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/fsl-asoc-card/colibri-imx6.conf

Source group: `group-023158-b351a0b2e7ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/fsl-asoc-card/apalis-imx6.conf`

### Purpose
Defines an ALSA UCM2 machine profile entry for the Toradex Apalis iMX6 card, exposing a default `HiFi` use case and baseline mixer initialization at boot.

### Important symbols / configuration
- `Syntax 4`: Uses UCM syntax version 4.
- `SectionUseCase."HiFi"`:
  - `File "/NXP/iMX6/Toradex/apalis-imx6/HiFi.conf"`: Delegates detailed HiFi routing/device setup to this external file.
  - `Comment "Default"`: Marks it as the default use case label.
- `BootSequence` mixer controls (`cset`):
  - Enables headphone playback switch.
  - Sets headphone playback volume to `114`.
  - Sets PCM playback volume to `144`.
  - Enables capture switch.
  - Sets capture volume to `12`.

### Dependencies
- ALSA UCM2 parser supporting syntax 4.
- Existing referenced file: `/NXP/iMX6/Toradex/apalis-imx6/HiFi.conf`.
- Kernel/ASoC driver exposing controls with exact names used in `cset` commands.

### Integration role
Acts as the board-specific entry point under `fsl-asoc-card`, wiring this machine to shared UCM behavior via `HiFi.conf` and enforcing startup mixer defaults for playback/capture usability.

### Risks
- Hard-coded control names can break if driver control names differ across kernel versions/board variants.
- Fixed numeric volumes may be too loud/quiet on some hardware revisions.
- Missing referenced `HiFi.conf` would make the use case incomplete or fail load.

### Study notes
- Compare with other Toradex i.MX6 profiles to identify reusable defaults vs board-specific tuning.
- Validate actual dB mapping of values `114/144/12` in codec controls when auditing gain staging.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/fsl-asoc-card/colibri-imx6.conf`

### Purpose
Defines the ALSA UCM2 machine profile entry for Toradex Colibri iMX6 with the same default `HiFi` use case pattern and boot-time mixer initialization.

### Important symbols / configuration
- `Syntax 4`.
- `SectionUseCase."HiFi"`:
  - `File "/NXP/iMX6/Toradex/colibri-imx6/HiFi.conf"` (board-specific path differs from Apalis).
  - `Comment "Default"`.
- `BootSequence` is identical to Apalis:
  - `Headphone Playback Switch` = `on`
  - `Headphone Playback Volume` = `114`
  - `PCM Playback Volume` = `144`
  - `Capture Switch` = `on`
  - `Capture Volume` = `12`

### Dependencies
- ALSA UCM2 syntax 4 support.
- Referenced file: `/NXP/iMX6/Toradex/colibri-imx6/HiFi.conf`.
- Matching mixer control names provided by the active ASoC card/codec driver.

### Integration role
Provides Colibri-specific binding into the same `fsl-asoc-card` UCM hierarchy, selecting its own HiFi include file while reusing the same startup mixer policy.

### Risks
- Same fragility around exact mixer control names and static volume constants.
- Shared boot defaults across different boards may hide board-specific analog/headphone gain differences.
- If include path is wrong/missing, runtime use case activation will fail.

### Study notes
- Diff this with Apalis file: only include path changes, suggesting near-template usage.
- Investigate whether duplicated `BootSequence` should be centralized to reduce maintenance drift.

