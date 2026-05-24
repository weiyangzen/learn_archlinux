# Research: sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/hdaudioB0D2/hdaudioB0D2-HiFi.conf

Source group: `group-022942-336155d329c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/hdaudioB0D2/hdaudioB0D2-HiFi.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/hdaudioB0D2/hdaudioB0D2-HiFi.conf)
- **Purpose**: Defines the `HiFi` playback profile content for Intel AVS `hdaudioB0D2`, specifically HDMI output endpoints.
- **Important symbols/config**:
  - `Include.hdmi.File "/codecs/hda/hdmi.conf"` pulls shared HDMI macro definitions.
  - Three unconditional blocks (`If.hdmi1/2/3` with `AlwaysTrue`) each instantiate an HDMI device mapping:
    - HDMI #1 -> `Device 1`, `Priority 500`
    - HDMI #2 -> `Device 2`, `Priority 600`
    - HDMI #3 -> `Device 3`, `Priority 700`
- **Dependencies**: Relies on `/codecs/hda/hdmi.conf` to provide the `Macro...HDMI` implementation and expected fields (`Number`, `Device`, `Priority`).
- **Integration role**: Supplies the concrete endpoint setup used when the parent card-level UCM file activates `HiFi`.
- **Risks/observations**:
  - `True.Macro.hdmi1.HDMI` is reused in all three `If` blocks (including hdmi2/3). This may be valid due to branch scoping, but it is a maintenance/readability risk and could indicate copy/paste ambiguity.
  - `AlwaysTrue` means all three definitions are always exposed; no runtime gating by hardware detection is shown here.
- **Study notes**:
  - Priority ordering suggests HDMI #3 is preferred over #2 over #1 if policy chooses highest priority.
  - To understand exact behavior, the macro body in `codecs/hda/hdmi.conf` is the key next file to inspect.

## [sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/hdaudioB0D2/hdaudioB0D2.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/hdaudioB0D2/hdaudioB0D2.conf)
- **Purpose**: Card-level UCM entry point for `hdaudioB0D2`; declares available use case(s).
- **Important symbols/config**:
  - `Syntax 6` sets UCM parser syntax version.
  - `SectionUseCase."HiFi"` maps to `/Intel/avs/hdaudioB0D2/hdaudioB0D2-HiFi.conf` with comment `"Play HiFi quality Music"`.
- **Dependencies**: Depends directly on the sibling `hdaudioB0D2-HiFi.conf` for actual device definitions.
- **Integration role**: Acts as the dispatcher file ALSA UCM loads first for this card; selects/labels the `HiFi` scenario for user space policy managers.
- **Risks/observations**:
  - Only one use case (`HiFi`) is declared here; no alternate profiles (e.g., voice/low-power) are present in this snippet.
- **Study notes**:
  - This file is minimal by design; meaningful behavior is in the referenced use-case file and included codec macro files.

