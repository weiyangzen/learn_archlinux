## `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/mt8183_mt6358_t/mt8183_mt6358_t.conf`

### Purpose
Machine-specific ALSA UCM2 top-level config for MediaTek `mt8183` + `mt6358` platform variant (`_t`).  
It defines:
- UCM syntax version (`Syntax 6`)
- a single default use case (`HiFi` via `HiFi.conf`)
- boot-time mixer initialization (`BootSequence`) to establish a known audio routing baseline.

### Important Symbols / Configuration
- `Syntax 6`: selects UCM language/feature level expected by ALSA UCM parser.
- `SectionUseCase."HiFi"`:
  - `File "HiFi.conf"` delegates detailed verb/device setup to sibling file.
  - `Comment "Default"` marks it as default profile.
- `BootSequence [ ... ]`: ordered `cset` mixer control writes, including:
  - Speaker path: `I2S3_CH1/CH2 DL1_CH1/CH2` enabled.
  - Headphone defaults: `Headphone Volume 17`, HP mux and ADDA DL routing values set.
  - Internal mic path: enables digital mic (`MTKAIF_DMIC 1`), selects mic type mux, maps UL3 channels.
  - Headset mic path: sets PGA/ADC mux and gain, then overrides `UL3_CH1 ADDA_UL_CH1` to `0`.

### Dependencies
- ALSA UCM runtime supporting syntax 6.
- Kernel ASoC driver exposing **exactly matching mixer control names** (all `cset "name='...'"` entries).
- External `HiFi.conf` in same directory for actual use-case behavior.
- Underlying codec/SoC routing graph for mt8183/mt6358_t variant.

### Integration Role
This file is the entrypoint profile for the board in `alsa-ucm-conf`.  
At UCM initialization, `BootSequence` preconditions mixer state before higher-level verb/device actions from `HiFi.conf`, reducing undefined power-on routing and making default playback/capture predictable.

### Risks / Fragility
- Control-name drift in kernel drivers breaks boot init silently or partially.
- Ordering-sensitive routes: later `cset` can override earlier ones (notably `UL3_CH1 ADDA_UL_CH1` set to `1` then later `0`), which may be intentional but easy to misread/regress.
- Hardcoded volume (`Headphone Volume 17`) may be suboptimal across hardware revisions/local policies.
- If `HiFi.conf` assumes different initial states, subtle capture/playback bugs can appear.

### Study Notes
- Verify whether dual assignments of `UL3_CH1 ADDA_UL_CH1` represent mode handoff vs. leftover conflict.
- Cross-read `HiFi.conf` to understand final active routes and when internal vs headset mic paths are switched.
- For debugging, map each mixer control to DAPM widgets/routes in the mt8183/mt6358 ASoC driver to confirm intent.
