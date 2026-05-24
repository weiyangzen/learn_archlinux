# Research: sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Presonus/Revelator-IO-44-HiFi.conf

Source group: `group-023044-645701006fcc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Presonus/Revelator-IO-44-HiFi.conf`

### Purpose
Defines the **HiFi UCM device topology** for Presonus Revelator IO 44 by splitting one multi-channel USB interface into multiple logical ALSA endpoints (playback and capture).

### Important symbols / configuration
- `Include.pcm_split.File "/common/pcm/split.conf"`
  - Pulls in `SplitPCM`/`SplitPCMDevice` macro machinery.
- `Macro` block defines reusable split PCMs:
  - `revelator_stereo_out`: Playback, logical 2ch over HW 6ch.
  - `revelator_stereo_in`: Capture, logical 2ch over HW 8ch.
  - `revelator_mono_in`: Capture, logical 1ch over HW 8ch.
- `SectionDevice.*` maps named UCM devices to specific channel pairs/singles:
  - Playback:
    - `Line1` -> ch 0/1 (“Playback L/R”), priority 100
    - `Line2` -> ch 2/3 (“Virtual Output A”), priority 200
    - `Line3` -> ch 4/5 (“Virtual Output B”), priority 300
  - Capture:
    - `Mic1` -> ch 0 mono (“Microphone”), priority 100
    - `Mic2` -> ch 1 mono (“Headset Mic”), priority 200
    - `Line4` -> ch 2/3 (“Line In L/R”), priority 300
    - `Line5` -> ch 4/5 (“Stream Mix A”), priority 400
    - `Line6` -> ch 6/7 (“Stream Mix B”), priority 500

### Dependencies
- Hard dependency on shared UCM macro file: `/common/pcm/split.conf`.
- Relies on ALSA UCM parser semantics for `Macro.*` and `SectionDevice`.

### Integration role
This is the **functional per-use-case routing map**: it exposes user-facing ALSA devices from the raw USB channel layout so desktop/session audio stacks can select meaningful endpoints.

### Risks / gotchas
- Channel mapping correctness is critical; wrong indices silently route wrong sources/sinks.
- Priority ordering influences default device picks in UCM consumers.
- Repeated `HWChannelPos*` definitions (FL/FR or MONO repeated) are intentional for split abstraction, but easy to misread as duplication errors.

### Study notes
- Treat this file as the “channel breakout table.”
- To debug device confusion, verify `SectionDevice` `Channel*` indices first.
- Mono mic splits (`Mic1`, `Mic2`) are separate channels of the same 8ch capture stream.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Presonus/Revelator-IO-44.conf`

### Purpose
Top-level UCM profile entry for the Revelator IO 44; selects the HiFi use case and defines direct-hardware capabilities.

### Important symbols / configuration
- `Comment "Presonus Revelator IO 44"`: card descriptor.
- `SectionUseCase."HiFi"` with file:
  - `File "/USB-Audio/Presonus/Revelator-IO-44-HiFi.conf"`
- `Include.dhw.File "/common/directm.conf"`
- `Macro.0.DirectUseCase { Id="Direct" PlaybackChannels=6 CaptureChannels=8 }`
  - Declares direct mode channel counts matching the hardware stream widths.

### Dependencies
- Depends on referenced HiFi file and shared direct-mode include:
  - `/USB-Audio/Presonus/Revelator-IO-44-HiFi.conf`
  - `/common/directm.conf`

### Integration role
Acts as the **entry point profile**: binds card identity to use case definitions and direct-mode metadata consumed by ALSA UCM.

### Risks / gotchas
- If `PlaybackChannels`/`CaptureChannels` diverge from real USB descriptor or HiFi split assumptions, direct mode and logical splits can disagree.
- Broken include paths would make the card unusable in UCM.

### Study notes
- Read this file first for profile wiring, then the HiFi file for actual endpoint mapping.
- Channel cardinality here (`6 out / 8 in`) is the anchor for validating all downstream split definitions.

