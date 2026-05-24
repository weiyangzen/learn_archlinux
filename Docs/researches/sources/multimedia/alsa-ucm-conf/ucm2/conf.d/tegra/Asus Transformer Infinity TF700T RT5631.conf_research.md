# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/tegra/Asus Transformer Infinity TF700T RT5631.conf

Source group: `group-023203-f9f2a871e59c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/tegra/ASUS Google Nexus 7 ALC5642.conf`
- **Purpose:** Minimal UCM card entry for Nexus 7 (2012), exposing a single `HiFi` use case.
- **Important symbols/config:** `Syntax 4`; `SectionUseCase."HiFi"` points to `/Tegra/rt5640/Google-Nexus-7-HiFi.conf`.
- **Dependencies:** Relies on that referenced RT5640 profile file and matching ALSA control names in the Tegra+codec driver stack.
- **Integration role:** Acts as a model-specific dispatcher file in `conf.d/tegra`, delegating real routing/policy to shared codec path config.
- **Risks:** If include path or codec naming drifts, card may appear but use case activation fails.
- **Study notes:** Good example of “thin wrapper” UCM file with no `BootSequence`.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/tegra/Acer Iconia Tab A500 WM8903.conf`
- **Purpose:** Minimal UCM mapping for Acer A500 playback profile.
- **Important symbols/config:** `Syntax 4`; `HiFi` use case includes `/Tegra/wm8903/Acer-A500-HiFi.conf`.
- **Dependencies:** External WM8903 HiFi include and compatible ALSA mixer/control namespace.
- **Integration role:** Device alias layer selecting the right shared WM8903 use-case implementation.
- **Risks:** No local fallback/boot init; behavior depends entirely on included profile quality.
- **Study notes:** Same pattern as Nexus file but with WM8903 backend.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/tegra/Asus EeePad Slider WM8903.conf`
- **Purpose:** ASUS Transformer-family WM8903 card init + HiFi mapping.
- **Important symbols/config:** `Syntax 4`; extensive `BootSequence` (`HPF`, `DRC`, per-output volumes/switches, `ADC Input DMIC`, speaker DAC mixer enables); `HiFi` include `/Tegra/wm8903/Asus-Transformer-HiFi.conf`.
- **Dependencies:** WM8903 driver exposing listed controls; shared Transformer HiFi include.
- **Integration role:** Establishes safe/default analog-digital path state before use-case-specific enablement.
- **Risks:** Hardcoded volumes/switches can overfit one board revision; control name mismatch breaks init.
- **Study notes:** Reused baseline likely shared across several ASUS WM8903 Tegra devices.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/tegra/Asus EeePad Transformer WM8903.conf`
- **Purpose:** Same functional role as Slider file for another Transformer model.
- **Important symbols/config:** Identical `BootSequence` and identical `HiFi` include (`/Tegra/wm8903/Asus-Transformer-HiFi.conf`), `Syntax 4`.
- **Dependencies:** Same WM8903 control map and shared include.
- **Integration role:** Device-specific filename for autodetection while reusing common policy.
- **Risks:** Duplication across files increases maintenance drift risk if one copy is edited alone.
- **Study notes:** Candidate for deduplication through symlink/include indirection if project policy allows.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/tegra/Asus Transformer Infinity TF700T RT5631.conf`
- **Purpose:** RT5631-based Transformer init with richer analog routing setup plus HiFi mapping.
- **Important symbols/config:** `Syntax 4`; large `BootSequence` configuring playback switches, `PCM Playback Volume 255`, mic modes/boost, mux graph (`OUTMIX*`, `SPKMIX*`, `HPVOL`), `SPK Ratio Control 1.99x`; `HiFi` include `/Tegra/rt5631/Asus-Transformer-HiFi.conf`.
- **Dependencies:** RT5631 ALSA controls exactly matching names; external HiFi include.
- **Integration role:** Encodes codec routing topology defaults (headphone/speaker/mic) before use-case activation.
- **Risks:** Maxed PCM volume and many forced routes may cause clipping/noise on variant hardware.
- **Study notes:** Good reference for RT5631 path programming compared with simpler WM8903 files.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/tegra/Asus Transformer Pad TF300T WM8903.conf`
- **Purpose:** WM8903 Transformer Pad bootstrap + HiFi use case.
- **Important symbols/config:** Same `BootSequence` pattern as other WM8903 Transformer configs; `Syntax 4`; include `/Tegra/wm8903/Asus-Transformer-HiFi.conf`.
- **Dependencies:** WM8903 mixer control compatibility and shared include file.
- **Integration role:** Per-model entry binding to common Transformer WM8903 audio policy.
- **Risks:** Copy-paste config can hide model-specific quirks that need divergent defaults.
- **Study notes:** Another duplicate of the ASUS WM8903 baseline profile wrapper.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/tegra/Asus Transformer Pad TF300TG RT5631.conf`
- **Purpose:** RT5631 Transformer Pad variant init and HiFi mapping.
- **Important symbols/config:** Same RT5631 `BootSequence` as TF700T/TF201 family; `Syntax 4`; include `/Tegra/rt5631/Asus-Transformer-HiFi.conf`.
- **Dependencies:** RT5631 control map and shared include.
- **Integration role:** Model-specific handle reusing common RT5631 Transformer setup.
- **Risks:** Shared aggressive defaults may not fit modem/regional board variants (`TG` SKU).
- **Study notes:** Pattern indicates strong reuse by SKU naming rather than config specialization.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/tegra/Asus Transformer Pad TF300TL RT5631.conf`
- **Purpose:** RT5631-based TF300TL entry with same initialization and HiFi mapping.
- **Important symbols/config:** Identical RT5631 `BootSequence`; `Syntax 4`; include `/Tegra/rt5631/Asus-Transformer-HiFi.conf`.
- **Dependencies:** Same as other RT5631 Transformer configs.
- **Integration role:** Provides separate card identity while inheriting common behavior.
- **Risks:** Maintenance duplication and potential unnoticed divergence from real TL hardware needs.
- **Study notes:** Near-clone file; compare only if debugging SKU-specific regressions.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/tegra/Asus Transformer Prime TF201 RT5631.conf`
- **Purpose:** RT5631 Transformer Prime init profile plus HiFi use case.
- **Important symbols/config:** Same RT5631 route/volume/mux boot settings; `Syntax 4`; include `/Tegra/rt5631/Asus-Transformer-HiFi.conf`.
- **Dependencies:** RT5631 control naming, shared HiFi profile.
- **Integration role:** Device-specific entry point for ALSA UCM discovery.
- **Risks:** Repeated static settings across many files can make bug fixes error-prone.
- **Study notes:** Together with TF300/TF700 files, forms a clear RT5631 family cluster.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/tegra/Compal PAZ00.conf`
- **Purpose:** Older PAZ00 (ALC5632) card config covering both playback and recording use cases.
- **Important symbols/config:** `Syntax 2`; card comment `"PAZ00 alc5632"`; `BootSequence` sets master/headphone/speaker levels, muxes, DMIC path, explicit mic gain fixes, speaker enable; `SectionUseCase."HiFi"` -> `/Tegra/alc5632/HiFi.conf`; `SectionUseCase."Record"` -> `/Tegra/alc5632/Record.conf`.
- **Dependencies:** ALC5632 control naming and both referenced include files.
- **Integration role:** More self-contained than thin wrappers; preconditions both playback and capture path.
- **Risks:** `Rec Capture Volume` is set high then reset to `0`; ordering is intentional but easy to misread/alter incorrectly.
- **Study notes:** Only file here with dual use cases (`HiFi` + `Record`) and explicit inline workaround comments.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/tegra/GoogleNyanBig.conf`
- **Purpose:** Nyan platform internal card default HiFi profile with codec initialization.
- **Important symbols/config:** `Syntax 2`; `HiFi` include `/Tegra/max98090/HiFi.conf`; `BootSequence` disables DSP EQ/biquad, sets filter mode/music path, configures MIC2/DMIC ADC routing, gain levels, DC blocking, speaker/headphone switches.
- **Dependencies:** MAX98090 controls and referenced HiFi include.
- **Integration role:** Establishes conservative processing-off baseline and explicit input/output routing defaults.
- **Risks:** Contains repeated control writes; harmless but can obscure true minimal required sequence.
- **Study notes:** Useful to inspect for ChromeOS/Tegra-era “Nyan” audio defaults and capture path choices.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/tegra/GoogleNyanBlaze.conf`
- **Purpose:** Same Nyan internal-card configuration pattern for Blaze variant.
- **Important symbols/config:** `Syntax 2`; same `HiFi` include `/Tegra/max98090/HiFi.conf`; `BootSequence` mirrors NyanBig including EQ-off, MIC2 routing, DC blocking, speaker/headphone toggles.
- **Dependencies:** Same MAX98090 control space and shared include.
- **Integration role:** Variant-specific filename with effectively shared init policy.
- **Risks:** Full duplication with NyanBig can drift if edited independently.
- **Study notes:** Compare with NyanBig during regressions; expected behavior should match closely.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/tegra/LG Optimus 4X HD MAX98089.conf`
- **Purpose:** LG Tegra phone profile for MAX98089 with media and call use cases.
- **Important symbols/config:** `Syntax 4`; `BootSequence` sets mic/input/ADC gains, `DAI1 Filter Mode Music`, disables EQ, turns endpoint switches off by default, pre-enables right speaker DAC mixer links; use cases: `HiFi` -> `/Tegra/max98089/lge-x3-HiFi.conf`, `Voice Call` -> `/Tegra/max98089/lge-x3-VoiceCall.conf`.
- **Dependencies:** MAX98089 control names and both LGE include files.
- **Integration role:** Phone-oriented baseline separating playback and telephony policy via dedicated use-case includes.
- **Risks:** Default-off endpoint switches require use-case files to fully enable paths; missing steps there yields silent output.
- **Study notes:** Only set in this group with explicit telephony (`Voice Call`) use case besides media.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/tegra/LG Optimus Vu MAX98089.conf`
- **Purpose:** Same MAX98089 LG profile structure for Optimus Vu SKU.
- **Important symbols/config:** `Syntax 4`; boot settings and two use cases (`HiFi`, `Voice Call`) are identical to Optimus 4X file.
- **Dependencies:** Same `lge-x3-HiFi.conf` and `lge-x3-VoiceCall.conf` plus MAX98089 control compatibility.
- **Integration role:** Separate model entry name mapped to shared LG X3 audio behavior.
- **Risks:** Duplicate file maintenance; any one-sided edit can create unintentional model divergence.
- **Study notes:** Appears intentionally shared between P880/P895 family as comment suggests.

