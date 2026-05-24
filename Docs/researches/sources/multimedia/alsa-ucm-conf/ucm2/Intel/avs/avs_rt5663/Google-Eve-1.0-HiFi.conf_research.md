# Research: sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/avs_rt5663/Google-Eve-1.0-HiFi.conf

Source group: `group-022940-ef5ab54653a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/avs_rt5663/Google-Eve-1.0-HiFi.conf`
- **Purpose:** Defines HiFi device-level endpoints for a headset path on Google Eve (playback headphones + capture mic).
- **Important symbols/configuration:**  
  - `SectionDevice."Headphones"` and `SectionDevice."Mic"`  
  - `PlaybackPCM/CapturePCM "hw:${CardId},1"` (both bound to PCM device 1)  
  - `PlaybackMixerElem "DAC"`, `CaptureMixerElem "Headset Mic"`  
  - `JackControl` names for jack-aware routing  
  - `EnableSequence`/`DisableSequence` toggling `Headphone Jack Switch` and `Headset Mic Switch`
- **Dependencies:** ALSA UCM2 parser, `CardId` substitution, and kernel-exposed mixer controls with exact names (RT5663/AVS stack).
- **Integration role:** This file is referenced by the board-level `Google-Eve-1.0.conf` `HiFi` use case and handles per-device on/off behavior.
- **Risks:** Hardcoded control strings and PCM index can break if topology/driver control names or PCM numbering change.
- **Study notes:** Very similar to Soraka HiFi file, suggesting shared codec path with board-specific boot defaults elsewhere.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/avs_rt5663/Google-Eve-1.0.conf`
- **Purpose:** Board-level UCM entrypoint for Google Eve; selects HiFi profile and applies initial codec state.
- **Important symbols/configuration:**  
  - `Syntax 6`  
  - `SectionUseCase."HiFi"` -> `/Intel/avs/avs_rt5663/Google-Eve-1.0-HiFi.conf`  
  - `BootSequence` sets baseline controls: headphone volume (`16`), mic switch off, ADC mix on, capture volume (`35`), DAC L/R mux, and STO1 DAC mix switches on.
- **Dependencies:** Matching ALSA controls (`cset` names) exposed by the AVS+RT5663 machine/codec driver.
- **Integration role:** Loaded first for this machine profile; boot controls establish routing/gain before device sections are enabled.
- **Risks:** Fixed gain/routing assumptions may cause level/routing regressions across firmware/driver revisions; missing control names can cause partial init.
- **Study notes:** Compared with Soraka, this profile programs more DAC routing explicitly, indicating board-specific startup requirements.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/avs_rt5663/HP-Soraka-1.0-HiFi.conf`
- **Purpose:** Defines HiFi headset playback/capture devices for HP Soraka.
- **Important symbols/configuration:** Same structure as Eve HiFi: `Headphones` + `Mic`, both on `hw:${CardId},1`, with jack-linked enable/disable switch control.
- **Dependencies:** Same UCM2 + ALSA control-name dependencies (`Headphone Jack Switch`, `Headset Mic Switch`, etc.).
- **Integration role:** Referenced by `HP-Soraka-1.0.conf` for the `HiFi` use case; provides endpoint behavior rather than boot defaults.
- **Risks:** Same fragility around exact control naming and PCM device index.
- **Study notes:** Near-identical to Eve HiFi file; likely intentional reuse for shared RT5663 signal path.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/avs_rt5663/HP-Soraka-1.0.conf`
- **Purpose:** Board-level UCM profile for HP Soraka with HiFi use case binding and minimal boot initialization.
- **Important symbols/configuration:**  
  - `Syntax 6`  
  - `SectionUseCase."HiFi"` -> `/Intel/avs/avs_rt5663/HP-Soraka-1.0-HiFi.conf`  
  - `BootSequence`: disables headphone/mic switches, sets headphone volume (`16`), enables `STO1 ADC MIXL ADC1`.
- **Dependencies:** ALSA control set must include listed `cset` controls; depends on defaults/topology for controls not explicitly programmed.
- **Integration role:** Machine-level baseline state before device activation through the HiFi sub-profile.
- **Risks:** Fewer explicit boot routing controls than Eve may rely on driver defaults; behavior can drift if defaults change.
- **Study notes:** Key board difference vs Eve is simpler boot sequence, useful focal point when debugging cross-device audio init mismatches.

