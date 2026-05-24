# Research: sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/avs_max98927/Google-Eve-1.0-HiFi.conf

Source group: `group-022937-4b9f0230d1c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/avs_max98927/Google-Eve-1.0-HiFi.conf`
- **Purpose:** Defines the `Speaker` device behavior for the Eve `HiFi` use case.
- **Important symbols/config:**
  - `SectionDevice."Speaker"` with `Comment "Speakers"`.
  - `PlaybackPCM "hw:${CardId},1"` routes playback to PCM device 1 on the selected ALSA card.
  - `PlaybackChannels 2` enforces stereo.
  - `PlaybackMixerElem "DSP"` ties mixer path selection to a DSP mixer element.
- **Dependencies:**
  - `${CardId}` must be provided by UCM runtime.
  - ALSA card must expose PCM `,1` and mixer element `"DSP"`.
- **Integration role:** Included by the board-level `Google-Eve-1.0.conf` as the `HiFi` use-case device definition.
- **Risks:**
  - Hardcoded PCM device index can break if topology/card numbering differs.
  - Missing/renamed mixer element (`DSP`) causes route/control failures.
- **Study notes:** Minimal device-only definition; board tuning is not here, it is in BootSequence of the parent config.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/avs_max98927/Google-Eve-1.0.conf`
- **Purpose:** Top-level UCM config for Google Eve board with MAX98927 on Intel AVS.
- **Important symbols/config:**
  - `Syntax 6` (UCM2 grammar version).
  - `SectionUseCase."HiFi"` includes `/Intel/avs/avs_max98927/Google-Eve-1.0-HiFi.conf`.
  - `BootSequence` initializes mux, speaker/digital volumes, speaker switches, boost voltage, and current limit.
- **Dependencies:**
  - Referenced HiFi file path must exist.
  - Kernel/driver must expose all listed controls (e.g., `Left DAI Sel Mux`, `Left Current Limit`).
- **Integration role:** Entry point UCM profile loaded by ALSA use-case manager; applies amp/path defaults at profile bring-up.
- **Risks:**
  - Incorrect control names/values cause silent failures or bad audio path.
  - Aggressive gain/current settings can increase distortion, power, or thermal stress depending on hardware tolerance.
- **Study notes:** Eve uses lower speaker volume (`3`) and digital volume (`60`), plus explicit boost voltage and numeric current limit (`7`) unlike Soraka.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/avs_max98927/HP-Soraka-1.0-HiFi.conf`
- **Purpose:** Defines `Speaker` device for Soraka `HiFi` use case, including sensing toggles.
- **Important symbols/config:**
  - Same core playback mapping as Eve (`hw:${CardId},1`, stereo, `DSP` mixer element).
  - `EnableSequence` turns on `Left/Right VI Sense Switch`.
  - `DisableSequence` turns off `Left/Right VI Sense Switch`.
- **Dependencies:**
  - Requires VI sense mixer controls to exist.
  - Depends on runtime `CardId` and matching PCM/mixer topology.
- **Integration role:** Device fragment consumed by `HP-Soraka-1.0.conf` for `HiFi`.
- **Risks:**
  - If VI sense controls are absent, enable/disable transitions may fail.
  - Additional sensing path may affect power/noise if left enabled unexpectedly.
- **Study notes:** Key difference vs Eve HiFi file is explicit VI sense lifecycle management.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/avs_max98927/HP-Soraka-1.0.conf`
- **Purpose:** Top-level Soraka board UCM profile and boot-time amp/path tuning.
- **Important symbols/config:**
  - `Syntax 6`.
  - `SectionUseCase."HiFi"` includes `/Intel/avs/avs_max98927/HP-Soraka-1.0-HiFi.conf`.
  - `BootSequence` sets DAI mux, higher speaker volume (`5`), digital volume (`56`), speaker switches, and current limit (`3.00A`).
- **Dependencies:**
  - Included HiFi file and all listed kcontrols must match active codec/topology.
- **Integration role:** Board-specific initialization profile for ALSA UCM; pairs with HiFi device file for runtime route/control behavior.
- **Risks:**
  - Current-limit value format (`3.00A`) is string/unit-specific; parser/control expectation mismatch can fail.
  - Board-tuned gains differ from Eve; porting without retuning may cause clipping or low output.
- **Study notes:** Soraka tuning differs materially from Eve (gain/current conventions) and relies on HiFi file’s VI sense enable/disable behavior.

