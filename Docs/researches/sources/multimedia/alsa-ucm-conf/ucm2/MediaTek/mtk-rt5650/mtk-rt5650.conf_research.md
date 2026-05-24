# Research: sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mtk-rt5650/mtk-rt5650.conf

Source group: `group-022978-7d3b01416408`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mtk-rt5650/HDMI.conf`

- **Purpose**: Declares an HDMI playback device profile for this card.
- **Important symbols/config**:
  - `SectionDevice."HDMI"`: UCM device node.
  - `PlaybackPriority 200`: High preference among playback devices.
  - `PlaybackPCM "hw:${CardId},2"`: Routes HDMI to PCM device index `2`.
  - `JackControl "mtk-rt5650 HDMI Jack"`: Jack-detect control binding.
- **Dependencies**:
  - ALSA card exposing PCM `hw:<card>,2`.
  - Mixer/control element named exactly `mtk-rt5650 HDMI Jack`.
  - `${CardId}` provided by UCM runtime.
- **Integration role**: Included from `HiFi.conf`, making HDMI available under the `HiFi` use case.
- **Risks**:
  - PCM index mismatch breaks HDMI output.
  - Jack control rename/missing control breaks auto jack behavior.
- **Study notes**:
  - Validate active route with `aplay -D hw:<card>,2`.
  - Check control presence via `amixer controls`.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mtk-rt5650/HiFi.conf`

- **Purpose**: Main `HiFi` verb defining playback/capture endpoints and policy (priority/conflicts/mute rules).
- **Important symbols/config**:
  - `SectionVerb` with `Include.e.File "/codecs/rt5645/EnableSeq.conf"` and `TQ "HiFi"`.
  - Playback devices:
    - `Speaker` and `Headphones` conflict with each other.
    - Both use `PlaybackPCM "hw:${CardId},0"`.
    - `Headphones` has higher `PlaybackPriority 200` and `JackHWMute "Speaker"`.
    - Explicit headphone `DisableSequence` toggles headphone switches off.
  - HDMI inclusion: `Include.hdmi.File "/MediaTek/mtk-rt5650/HDMI.conf"`.
  - Capture devices:
    - `Mic` and `Headset` both use `CapturePCM "hw:${CardId},1"`.
    - `Headset` has higher `CapturePriority 200` and `JackHWMute "Mic"`.
    - Enable/disable sequences delegated to codec-level rt5645 fragments.
- **Dependencies**:
  - Multiple codec include fragments under `/codecs/rt5645/...`.
  - Mixer/control names (`Speaker`, `Headphone`, `ADC`, `IN`, switch/volume names) must match kernel control map.
  - PCM topology: playback on `,0`, capture on `,1`.
- **Integration role**: Core per-use-case behavior selected by top-level `mtk-rt5650.conf`.
- **Risks**:
  - Tight coupling to exact control names and rt5645 include files.
  - Priority/conflict policy may select unexpected path if jack detection is wrong.
  - Manual disable sequence can diverge from codec state if controls change.
- **Study notes**:
  - Useful to trace with `alsaucm` verb/device transitions and inspect resulting `cset`s.
  - Confirm conflict and `JackHWMute` behavior with plug/unplug tests.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mtk-rt5650/init.conf`

- **Purpose**: Board-specific boot-time mixer/routing initialization for mtk-rt5650.
- **Important symbols/config**:
  - `BootSequence` with fixed `cset` commands.
  - Enables switch matrix links (`O03 I05`, `O04 I06`, `O09 I17`, `O10 I18`).
  - Sets speaker amplification defaults:
    - `DAC1 Playback Volume 69`
    - `Speaker ClassD Playback Volume 6`
  - Configures ADC muxing/swap:
    - `IF2 ADC Mux IF_ADC1`
    - `RT5650 IF1 ADC1 Swap Mux L/R`
    - `Stereo1 ADC1 Mux ADC`
- **Dependencies**:
  - Kernel codec driver exposing these exact control names.
  - Assumed signal graph for this specific board wiring.
- **Integration role**: Applied from top-level card config after shared codec/card init includes.
- **Risks**:
  - Hardcoded gain can be too loud/quiet across hardware revisions.
  - Any control rename in driver breaks init.
  - Incorrect mux defaults can silently route wrong channels/sources.
- **Study notes**:
  - Compare boot state before/after UCM init using `amixer contents`.
  - Verify no pop/noise regressions during boot/use-case switch.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mtk-rt5650/mtk-rt5650.conf`

- **Purpose**: Top-level UCM profile entry for the MediaTek + ALC5650 card.
- **Important symbols/config**:
  - `Syntax 4`: Uses UCM syntax version 4.
  - `SectionUseCase."HiFi"` points to `/MediaTek/mtk-rt5650/HiFi.conf`.
  - Includes shared init layers:
    - `/lib/card-init.conf`
    - `/lib/ctl-remap.conf`
    - `/codecs/rt5645/init.conf`
    - `/MediaTek/mtk-rt5650/init.conf`
- **Dependencies**:
  - Correct include file availability and ordering.
  - Compatible UCM parser supporting syntax 4.
- **Integration role**: Entry point loaded by ALSA UCM for this card; wires generic library init + codec init + board overrides + use-case file.
- **Risks**:
  - Missing include file causes profile load failure.
  - Include ordering changes could alter final mixer state.
- **Study notes**:
  - Treat this as the include-chain root when debugging.
  - If behavior is wrong, inspect each included layer to find where control state diverges.

