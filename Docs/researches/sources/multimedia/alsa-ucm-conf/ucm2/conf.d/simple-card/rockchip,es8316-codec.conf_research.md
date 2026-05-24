# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/simple-card/rockchip,es8316-codec.conf

Source group: `group-023185-4e0ce5cd114a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/simple-card/Librem 5 Devkit.conf`
- **Purpose:** Minimal UCM entrypoint for Librem 5 Devkit simple-card profile.
- **Key config/symbols:** `Syntax 2`; `SectionUseCase."HiFi"` -> `File "HiFi.conf"`.
- **Dependencies:** Local `HiFi.conf` in same profile tree; ALSA UCM parser supporting syntax v2.
- **Integration role:** Declares available use case only; leaves routing/volumes to referenced `HiFi.conf`.
- **Risks:** If `HiFi.conf` missing/invalid, card has no usable use case.
- **Study notes:** Good baseline for “delegation-only” UCM card files.

### `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/simple-card/Librem 5.conf`
- **Purpose:** Librem 5 top-level UCM with default HiFi plus explicit boot-time mixer initialization.
- **Key config/symbols:** `Syntax 2`; `SectionUseCase."HiFi"` with `Comment "Default"`; `BootSequence` sets digital playback volume, disables many input paths, enables `INPGAR IN3R`, sets `Input Mixer Switch off,on`, routes speaker PGAs to `Mixer`.
- **Dependencies:** `HiFi.conf`; exact ALSA control names (`cset "name='...'"`) must exist on target codec/driver.
- **Integration role:** Establishes safe/known mixer state before normal use-case actions.
- **Risks:** Hard-coded control names/order are brittle across kernel/codec changes; boot sequence may override desired user defaults.
- **Study notes:** Focus on why only `INPGAR IN3R` is enabled and asymmetry of `Input Mixer Switch off,on`.

### `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/simple-card/PinePhone.conf`
- **Purpose:** Full PinePhone UCM card definition with separate music and voice-call modes.
- **Key config/symbols:** `Syntax 2`; use cases `HiFi` and `Voice Call`; `FixedBootSequence` for static routing (AIF1/AIF2/AIF3, DAC reverse mono mix, earpiece/headphone/line-out sources); `BootSequence` for playback/capture volumes; `SectionDefaults` to switch playback/capture paths off by default.
- **Dependencies:** External files `/Allwinner/A64/PinePhone/HiFi.conf`, `/Allwinner/A64/PinePhone/VoiceCall.conf`; SoC codec controls named exactly as configured.
- **Integration role:** Encodes device-specific topology (including modem path and mono speaker behavior) at card level.
- **Risks:** Routing assumptions (mono mix, modem path) can regress telephony/audio if driver semantics change; percent vs raw numeric volume mix can complicate tuning.
- **Study notes:** Distinction between `FixedBootSequence` (topology) and `BootSequence` (levels) is important for debugging.

### `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/simple-card/apalis-imx8.conf`
- **Purpose:** Toradex Apalis iMX8 default HiFi profile.
- **Key config/symbols:** `Syntax 4`; `SectionUseCase."HiFi"` -> `/Toradex/apalis-imx8/HiFi.conf`; boot enables headphone/lineout switches at `50%`.
- **Dependencies:** Referenced Toradex HiFi file; matching ALSA controls for headphone/lineout.
- **Integration role:** Thin board-level initializer adding startup audibility.
- **Risks:** Enabling outputs at boot may cause unintended playback leakage/pop depending on hardware state.
- **Study notes:** Syntax v4 indicates newer UCM style than older Librem/PinePhone files.

### `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/simple-card/apalis-nau8822.conf`
- **Purpose:** Toradex Apalis Eval Board (v1.2) profile for NAU8822-based audio path.
- **Key config/symbols:** `Syntax 4`; HiFi file `/IO-Boards/Toradex/apalis/eval-HiFi.conf`; boot sets `Headphone Volume` to `50%`.
- **Dependencies:** Shared IO-board HiFi config; NAU8822-exposed mixer control names.
- **Integration role:** Carrier-board shim reusing common Toradex IO-board policy.
- **Risks:** Single control initialization may be insufficient if mute/switch defaults differ per SoM.
- **Study notes:** Example of carrier-centric reuse across multiple SoMs.

### `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/simple-card/aquila-wm8904.conf`
- **Purpose:** Toradex Aquila dev carrier profile with WM8904-style capture path setup.
- **Key config/symbols:** `Syntax 4`; HiFi file `/IO-Boards/Toradex/aquila/dev-HiFi.conf`; boot sets `Headphone Volume 50%`, capture inverting muxes to `IN1L/IN1R`, `Capture Volume 31`.
- **Dependencies:** Shared Aquila HiFi file; codec controls for mux and capture gain.
- **Integration role:** Adds explicit analog input selection plus default listening level.
- **Risks:** Wrong mux defaults can silently break microphone capture; fixed gain may clip on hot inputs.
- **Study notes:** Mux programming here is a critical difference vs simpler Toradex files.

### `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/simple-card/colibri-imx7.conf`
- **Purpose:** Colibri iMX7 HiFi boot defaults for playback and capture.
- **Key config/symbols:** `Syntax 4`; HiFi file `/NXP/iMX7/Toradex/colibri-imx7/HiFi.conf`; boot enables headphone/capture switches and sets `Headphone Playback Volume 114`, `PCM Playback Volume 144`, `Capture Volume 12`.
- **Dependencies:** NXP/Toradex HiFi file; codec controls with raw-value ranges.
- **Integration role:** Device-specific starting gains for both playback and recording.
- **Risks:** Raw numeric values are opaque and hardware-specific; porting risk to variant codecs.
- **Study notes:** Compare numeric scales with other boards to infer codec register mapping.

### `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/simple-card/colibri-imx8x.conf`
- **Purpose:** Colibri iMX8X equivalent of iMX7 profile with near-identical boot policy.
- **Key config/symbols:** `Syntax 4`; HiFi file `/NXP/iMX8X/Toradex/colibri-imx8x/HiFi.conf`; same headphone/PCM/capture settings as iMX7 file.
- **Dependencies:** iMX8X-specific HiFi include and matching controls.
- **Integration role:** Keeps UX-consistent default levels across Colibri SoC generations.
- **Risks:** Copy-forward config may hide SoC/codec-specific optimal differences.
- **Study notes:** Strong candidate for deduplication audit if controls/ranges are truly identical.

### `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/simple-card/rk817_ext.conf`
- **Purpose:** Rockchip rk817 “external” card wrapper exposing HiFi use case.
- **Key config/symbols:** `Syntax 4`; `SectionUseCase."HiFi"` -> `/Rockchip/rk817-sound/HiFi.conf`.
- **Dependencies:** Shared rk817 HiFi file.
- **Integration role:** Alias/entrypoint for one rk817 card naming variant.
- **Risks:** No local boot defaults; behavior entirely delegated to shared file.
- **Study notes:** Compare with `rk817_int.conf` for naming-only differentiation.

### `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/simple-card/rk817_int.conf`
- **Purpose:** Rockchip rk817 “internal” card wrapper; functionally same as external variant.
- **Key config/symbols:** `Syntax 4`; `HiFi` -> `/Rockchip/rk817-sound/HiFi.conf`.
- **Dependencies:** Same shared rk817 config path.
- **Integration role:** Supports alternate machine-driver/card identity with common policy.
- **Risks:** Duplicate wrappers can drift if one is edited later.
- **Study notes:** Keep both files synchronized unless intentional divergence is needed.

### `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/simple-card/rockchip,es8316-codec.conf`
- **Purpose:** Rockchip + ES8316 UCM with explicit sane analog/digital baseline.
- **Key config/symbols:** `Syntax 3`; HiFi include `/Rockchip/es8316/HiFi.conf`; `BootSequence` disables speaker output, sets headphone/mixer/DAC/ADC gains, disables `ALC Capture Switch`, sets mic PGA gain, enables DAC-to-headphone mixer switches.
- **Dependencies:** ES8316 control namespace and ranges (e.g., HP vol `3`, DAC/ADC `192`, PGA `7`).
- **Integration role:** Prevents unsafe defaults and normalizes codec gain/routing before use cases.
- **Risks:** Fixed high digital gains can increase noise/distortion on some designs; mismatch in control ranges can fail initialization.
- **Study notes:** This is one of the most opinionated boot initializers in the group; useful reference for codec bring-up.

### `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/simple-card/tdx-smarc-wm8904.conf`
- **Purpose:** Toradex SMARC dev carrier profile with WM8904-like capture defaults.
- **Key config/symbols:** `Syntax 4`; HiFi include `/IO-Boards/Toradex/smarc/dev-HiFi.conf`; boot sets `Headphone Volume 50%`, `Left/Right Capture Inverting Mux` to `IN1L/IN1R`, `Capture Volume 31`.
- **Dependencies:** Shared SMARC HiFi file; mux and capture controls available.
- **Integration role:** Carrier-board policy layer for playback level and mic input routing.
- **Risks:** Input mux hardcoding may not match all attached module wiring.
- **Study notes:** Pattern mirrors Aquila/Verdin WM8904 files, suggesting shared analog front-end assumptions.

### `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/simple-card/verdin-nau8822.conf`
- **Purpose:** Toradex Verdin dev carrier profile for NAU8822 path.
- **Key config/symbols:** `Syntax 4`; HiFi include `/IO-Boards/Toradex/verdin/dev-HiFi.conf`; boot sets `Headphone Volume 50%`.
- **Dependencies:** Shared Verdin HiFi file and headphone volume control presence.
- **Integration role:** Lightweight wrapper for board-family reuse.
- **Risks:** Minimal boot setup may rely heavily on downstream `HiFi.conf` correctness.
- **Study notes:** Compare with Verdin WM8904 variant to isolate codec-specific deltas.

### `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/simple-card/verdin-wm8904.conf`
- **Purpose:** Toradex Dahlia carrier profile for Verdin-family WM8904-style setup.
- **Key config/symbols:** `Syntax 4`; HiFi include `/IO-Boards/Toradex/verdin/dahlia-HiFi.conf`; boot sets headphone volume, input muxes to `IN1L/IN1R`, and `Capture Volume 31`.
- **Dependencies:** Dahlia HiFi include; codec controls for mux/gain.
- **Integration role:** Extends basic Verdin setup with explicit capture-route initialization.
- **Risks:** Board comment text mentions Apalis family, which may confuse maintainers; mux assumptions must match actual PCB routing.
- **Study notes:** Check comment accuracy and keep metadata aligned with actual hardware naming.

