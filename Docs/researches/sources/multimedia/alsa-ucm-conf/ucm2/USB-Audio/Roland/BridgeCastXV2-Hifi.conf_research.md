# Research: sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Roland/BridgeCastXV2-Hifi.conf

Source group: `group-023049-4fef89bf53c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Roland/BridgeCast-Hifi.conf`
- **Purpose**: Defines the HiFi UCM device routing for Roland BridgeCast by splitting one multichannel USB PCM into multiple logical stereo playback/capture lines.
- **Important symbols/config**
  - `Include.pcm_split.File "/common/pcm/split.conf"`: pulls shared split-PCM macro definitions.
  - `SplitPCM` macros:
    - `bc_stereo_out`: playback, logical stereo, backing hardware stream has `HWChannels 8`.
    - `bc_stereo_in`: capture, logical stereo, backing hardware stream has `HWChannels 6`.
  - `SectionDevice."Line1"..."Line7"`:
    - Playback lines: Chat (0/1), Game (2/3), Music (4/5), System (6/7).
    - Capture lines: StreamMix (0/1), Mic (2/3), SFX (4/5).
    - Priorities encode default ordering (`PlaybackPriority`, `CapturePriority`).
- **Dependencies**: ALSA UCM2 parser, `pcm_split` macro library at `/common/pcm/split.conf`, and a device exposing expected 8-out/6-in channel layout.
- **Integration role**: Core per-device profile consumed by `BridgeCast.conf` `HiFi` use case.
- **Risks**
  - Hard-coded channel indices assume firmware/driver channel order stability.
  - Priority ordering may not match user expectations in all desktop stacks.
- **Study notes**: Baseline BridgeCast map uses contiguous output pairs (0-7), unlike later V2/XV2 files that remap some roles to higher channel pairs.

## `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Roland/BridgeCast.conf`
- **Purpose**: Thin UCM entrypoint declaring the BridgeCast `HiFi` use case.
- **Important symbols/config**
  - Top-level `Comment "Roland BridgeCast Hifi-Mode"`.
  - `SectionUseCase."HiFi"` points to `/USB-Audio/Roland/BridgeCast-Hifi.conf`.
- **Dependencies**: Depends entirely on the referenced `BridgeCast-Hifi.conf`.
- **Integration role**: Selector file ALSA uses to discover/use the BridgeCast HiFi profile.
- **Risks**: Minimal logic here; breakage mostly comes from wrong path or renamed target file.
- **Study notes**: Pattern matches standard UCM split between a lightweight `.conf` selector and detailed `-Hifi.conf`.

## `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Roland/BridgeCastV2-Hifi.conf`
- **Purpose**: V2 variant of BridgeCast HiFi routing with expanded playback channel space.
- **Important symbols/config**
  - Same split macro include and stereo logical model as BridgeCast.
  - `bc_stereo_out` uses `HWChannels 14` (vs 8 in BridgeCast).
  - Playback mapping:
    - Chat 0/1, Game 2/3, **Music 12/13**, **System 10/11**.
  - Capture mapping unchanged at 6 channels: StreamMix 0/1, Mic 2/3, SFX 4/5.
- **Dependencies**: Same ALSA UCM + split macro dependency; requires device exposing 14 playback channels.
- **Integration role**: Device-specific routing backend for `BridgeCastV2.conf`.
- **Risks**
  - Non-contiguous mapping (jump to 10/11 and 12/13) is fragile if USB interface descriptors change.
  - Unused intermediate output pairs may confuse troubleshooting.
- **Study notes**: V2 appears to reserve extra internal/output buses and relocates Music/System relative to original BridgeCast.

## `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Roland/BridgeCastV2.conf`
- **Purpose**: Declares the `HiFi` use case for BridgeCast V2.
- **Important symbols/config**
  - `Comment "Roland BridgeCast V2 Hifi-Mode"`.
  - `SectionUseCase."HiFi"` -> `/USB-Audio/Roland/BridgeCastV2-Hifi.conf`.
- **Dependencies**: `BridgeCastV2-Hifi.conf`.
- **Integration role**: UCM use-case anchor for the V2 hardware profile.
- **Risks**: Mostly path/config drift risk.
- **Study notes**: Same wrapper pattern as BridgeCast and XV2 selector files.

## `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Roland/BridgeCastXV2-Hifi.conf`
- **Purpose**: XV2 variant with even larger playback channel pool.
- **Important symbols/config**
  - `bc_stereo_out` configured with `HWChannels 16`.
  - Playback line assignments mirror V2-style offsets:
    - Chat 0/1, Game 2/3, System 10/11, Music 12/13.
  - Capture side remains 6-channel split (StreamMix/Mic/SFX).
- **Dependencies**: ALSA UCM split macro support; hardware expected to expose 16 playback channels.
- **Integration role**: Detailed XV2 routing used by `BridgeCastXV2.conf`.
- **Risks**
  - `SplitPCM` block shows duplicated `HWChannelPos6/7` entries before continuing to `8..15`; this may be a harmless typo or parser-tolerated redundancy, but it is a maintainability red flag.
  - Same channel-order fragility as other BridgeCast variants.
- **Study notes**: Compare against V2 file when auditing; only key delta should be channel count growth (14 -> 16), so extra anomalies stand out quickly.

## `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Roland/BridgeCastXV2.conf`
- **Purpose**: Declares HiFi use case for BridgeCast XV2.
- **Important symbols/config**
  - `Comment "Roland BridgeCast XV2 Hifi-Mode"`.
  - `SectionUseCase."HiFi"` points to `/USB-Audio/Roland/BridgeCastXV2-Hifi.conf`.
- **Dependencies**: Target XV2 HiFi file.
- **Integration role**: UCM entry selector for XV2.
- **Risks**: Low; primarily reference path correctness.
- **Study notes**: Comment text inside use case says `"BridgeCast MultiChannel"` (generic), unlike outer comment naming XV2 specifically.

## `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Roland/Quad-Capture-HiFi.conf`
- **Purpose**: HiFi routing for Roland Quad-Capture, exposing separate logical lines for main/coax I/O and mono input pair handling.
- **Important symbols/config**
  - Includes `/common/pcm/split.conf`.
  - `qc_stereo_out`: playback split over `HWChannels 4`.
  - `qc_input`: capture split over `HWChannels 6` with mixed channel semantics:
    - ch0/ch1 marked `MONO`, ch2-5 marked stereo pairs.
  - Devices:
    - Playback: Line1 = 3-4 (Coaxial), Line2 = 1-2 (Main).
    - Capture: Line3 = 3-4 (Coaxial stereo), Line4 = 1-2 with `MONO/MONO`.
- **Dependencies**: ALSA UCM split macro and device with this 4-out/6-in channel topology.
- **Integration role**: Functional mapping backend for `Quad-Capture.conf`.
- **Risks**
  - MONO channel labeling requires clients to interpret/handle channel metadata correctly.
  - Naming like `1-2 (1L+2R)` implies hardware-specific semantics that may be opaque without vendor docs.
- **Study notes**: Unlike BridgeCast family, this profile mixes stereo and mono capture semantics in one split definition.

## `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Roland/Quad-Capture.conf`
- **Purpose**: Declares Quad-Capture `HiFi` use case and links to detailed profile.
- **Important symbols/config**
  - `SectionUseCase."HiFi"` -> `/USB-Audio/Roland/Quad-Capture-HiFi.conf`.
  - Use-case comment text has typo: `"Roland Quand-Capture"` (likely intended `Quad-Capture`).
- **Dependencies**: `Quad-Capture-HiFi.conf`.
- **Integration role**: UCM top-level selector for this device.
- **Risks**: Typo is cosmetic unless tooling or docs parse comments for matching.
- **Study notes**: Follows same selector/backend split architecture as BridgeCast files.

