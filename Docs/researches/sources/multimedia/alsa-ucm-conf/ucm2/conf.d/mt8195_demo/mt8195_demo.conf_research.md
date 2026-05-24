# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/mt8195_demo/mt8195_demo.conf

Source group: `group-023168-b5492a7a277a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/mt8195_demo/mt8195_demo.conf`

### Purpose
Top-level ALSA UCM2 card profile for `mt8195_demo`. It declares a single `HiFi` use case and defines a `BootSequence` that pre-initializes mixer controls/routing so audio clients (notably PulseAudio per inline comment) can open devices successfully.

### Important Symbols / Configuration
- `Syntax 2`: Uses UCM2 syntax.
- `SectionUseCase."HiFi"`:
  - `File "/MediaTek/mt8195_demo/HiFi.conf"`: delegates detailed HiFi route/device policy to another file.
  - `Comment "Play high quality music"`: human-readable use-case label.
- `BootSequence [ ... ]`:
  - Volume safety init:
    - `Headset Volume = 0`
    - `Lineout Volume = 0`
  - Core mux setup:
    - `HP Mux = Audio Playback`
    - `LOL Mux = Playback`
    - `MISO0_MUX`, `MISO1_MUX = UL1_CH1`
    - `ADC_L_Mux = Left Preamplifier`
    - `PGA_L_Mux = AIN1`
    - `HDMI_OUT_MUX`, `DPTX_OUT_MUX = Connect`
  - Large batch of `Oxxx Ixxx Switch = on` controls:
    - Explicitly enables FE↔BE style links (per comment) before userspace starts.

### Dependencies
- ALSA UCM2 loader/interpreter.
- Kernel ASoC driver exposing all referenced controls with exact names.
- Referenced use-case file: `/MediaTek/mt8195_demo/HiFi.conf`.
- Userspace audio server behavior depends on this pre-routing (comment explicitly mentions PA/PulseAudio).

### Integration Role
This file acts as the board/card entry point in UCM hierarchy (`conf.d/...`). It provides boot-time baseline state and points to the use-case-specific policy file. Without this setup, PCM opens may fail due to missing frontend/backend linkage.

### Risks
- **Control-name fragility**: any kernel control rename/removal breaks init.
- **Over-eager enabling**: many switches forced `on` may increase power usage or create unintended active paths.
- **Static gain defaults**: line/headset forced to `0`; if misunderstood by scale semantics, could be mute or unsafe depending on TLV/control meaning.
- **Single-use-case limitation**: only `HiFi` declared; other scenarios are not represented here.

### Study Notes
- Next file to inspect for behavior details: `MediaTek/mt8195_demo/HiFi.conf` (device list, verbs/modifiers).
- Map `Oxxx Ixxx` controls to DAPM graph/driver widgets to understand exact FE/BE links.
- Verify whether PipeWire deployments rely on identical prelink assumptions or if this is PA-specific legacy guidance.

