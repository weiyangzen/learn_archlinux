# Research: sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/avs_dmic/DMIC-4ch-HiFi.conf

Source group: `group-022934-1abe1d8b28a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/avs_dmic/DMIC-2ch-HiFi.conf`
- **Purpose**: Defines the actual capture device settings for a digital microphone endpoint named `Mic`.
- **Important symbols/config**
  - `SectionDevice."Mic"`: UCM device block exposed to the use case.
  - `CapturePCM "hw:${CardId},2"`: Captures from ALSA hw device index `2` on the resolved card.
  - `CaptureChannels 2`: Declares 2-channel capture.
  - `CaptureMixerElem "DMIC"`: Associates capture path with mixer/control element `DMIC`.
- **Dependencies**
  - ALSA UCM variable expansion for `${CardId}`.
  - A real ALSA capture PCM at `hw:<card>,2`.
  - A mixer element/control named `DMIC`.
- **Integration role**: Referenced by `DMIC-2ch.conf` as the `HiFi` use-case payload.
- **Risks**
  - Hardcoded PCM device index (`2`) may not match all AVS card enumerations.
  - Control name `DMIC` must match kernel/control exposure exactly.
- **Study notes**: Structurally identical to the 4-channel HiFi file except channel count.

### `sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/avs_dmic/DMIC-2ch.conf`
- **Purpose**: Thin use-case wrapper selecting the 2-channel HiFi device config.
- **Important symbols/config**
  - `Syntax 6`: Uses UCM syntax version 6.
  - `SectionUseCase."HiFi"` with `File "/Intel/avs/avs_dmic/DMIC-2ch-HiFi.conf"`.
- **Dependencies**
  - UCM2 parser supporting syntax 6.
  - Included file path must resolve within UCM directory layout.
- **Integration role**: Entry profile/use-case selector that pulls in concrete `SectionDevice` details from the companion HiFi file.
- **Risks**
  - Single use-case only; no alternate modes or fallback paths defined here.
  - Comment says “Play HiFi quality Music” while this profile is mic capture-focused (potential semantic confusion).
- **Study notes**: This file is mostly dispatch/indirection, not hardware detail.

### `sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/avs_dmic/DMIC-4ch-HiFi.conf`
- **Purpose**: Defines a digital microphone capture device block for 4-channel operation.
- **Important symbols/config**
  - Same structure as 2ch HiFi.
  - `CapturePCM "hw:${CardId},2"` unchanged.
  - `CaptureChannels 4`: Key delta enabling 4-channel capture declaration.
  - `CaptureMixerElem "DMIC"` unchanged.
- **Dependencies**
  - Same as 2ch variant, plus platform support for 4-channel DMIC stream on that PCM endpoint.
- **Integration role**: Concrete device config consumed by `DMIC-4ch.conf` `HiFi` use case.
- **Risks**
  - If topology/firmware exposes fewer channels, 4-channel declaration can fail or downmix unexpectedly.
  - Same fragility around fixed PCM index and control name.
- **Study notes**: Primary variant axis in this family is channel count (2 vs 4), not routing endpoint.

### `sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/avs_dmic/DMIC-4ch.conf`
- **Purpose**: Use-case wrapper that selects the 4-channel HiFi capture definition.
- **Important symbols/config**
  - `Syntax 6`.
  - `SectionUseCase."HiFi"` includes `/Intel/avs/avs_dmic/DMIC-4ch-HiFi.conf`.
- **Dependencies**
  - UCM syntax 6 support.
  - Presence of included 4ch HiFi file.
- **Integration role**: Parallel entrypoint to `DMIC-2ch.conf`, choosing the 4-channel variant for the same logical `HiFi` use case.
- **Risks**
  - Same potential comment mismatch (“Play HiFi quality Music”) for a DMIC capture profile.
  - No explicit capability guard in-file; assumes platform/channel support externally.
- **Study notes**: Together with `DMIC-2ch.conf`, this forms a minimal profile selection layer over near-identical device definitions.

