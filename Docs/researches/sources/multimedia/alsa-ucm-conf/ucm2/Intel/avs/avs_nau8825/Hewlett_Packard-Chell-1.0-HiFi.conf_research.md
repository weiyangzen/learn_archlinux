# Research: sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/avs_nau8825/Hewlett_Packard-Chell-1.0-HiFi.conf

Source group: `group-022938-2a1d6d14c896`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/avs_nau8825/Acer-Lars-1.0.conf`
- Purpose: Machine profile entrypoint for Acer Lars boards using `avs_nau8825`; defines one `HiFi` use case and boot-time mixer defaults.
- Important symbols/config:
  - `Syntax 6`: UCM2 syntax version.
  - `SectionUseCase."HiFi"` -> includes shared profile `/Intel/avs/avs_nau8825/avs_nau8825-HiFi.conf`.
  - `BootSequence` sets:
    - `DAC Oversampling Rate` = `128`
    - `Headset Mic Switch` = `off`
    - `Mic Volume` = `255`
    - `Frontend PGA Volume` = `19`
- Dependencies: Relies on ALSA controls existing with exact names; depends on shared HiFi file for actual devices/PCMs.
- Integration role: Board-specific override layer on top of common `avs_nau8825` routing, mainly tuning initial analog/digital levels.
- Risks: Max mic gain (`255`) can raise noise/clipping risk; missing control names or changed codec kcontrol map will break sequence execution.
- Study notes: `Frontend PGA Volume` appears unique vs other board files, suggesting per-platform capture gain calibration.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/avs_nau8825/Google-Cave-1.0.conf`
- Purpose: Google Cave board profile, minimal variant of the same `HiFi` use case.
- Important symbols/config:
  - `SectionUseCase."HiFi"` -> shared `/Intel/avs/avs_nau8825/avs_nau8825-HiFi.conf`.
  - `BootSequence`:
    - `DAC Oversampling Rate` = `128`
    - `Headset Mic Switch` = `off`
    - `Mic Volume` = `255`
- Dependencies: Same dependency on shared HiFi definition and codec kcontrol names.
- Integration role: Lightweight board policy file with no extra DSP/filter controls.
- Risks: Same high mic gain risk; fewer explicit initializations may leave some controls at kernel/default state.
- Study notes: Compared to Acer/HPE files, this omits PGA/BIQ tuning, indicating simpler hardware tuning requirements.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/avs_nau8825/Hewlett_Packard-Chell-1.0-HiFi.conf`
- Purpose: HPE Chell-specific HiFi overlay extending common HiFi behavior, especially Mic processing.
- Important symbols/config:
  - `Include.top.File` pulls in common `avs_nau8825-HiFi.conf`.
  - Re-defines `SectionDevice."Mic"` with:
    - `EnableSequence`: sets non-zero `BIQ Coefficients` (20 comma-separated values).
    - `DisableSequence`: resets `BIQ Coefficients` to zeros.
- Dependencies: Depends on base HiFi device definitions and availability of `BIQ Coefficients` control.
- Integration role: Injects board-specific EQ/biquad coefficients when mic is active.
- Risks: Coefficient mismatch can degrade audio quality or stability; disable path must run reliably to avoid stale DSP state.
- Study notes: This file is an additive specialization pattern: include base, then override only targeted device behavior.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/avs_nau8825/Hewlett_Packard-Chell-1.0.conf`
- Purpose: Top-level UCM profile for HPE Chell, pointing to its custom HiFi overlay and initializing BIQ-related controls.
- Important symbols/config:
  - `SectionUseCase."HiFi"` -> `/Intel/avs/avs_nau8825/Hewlett_Packard-Chell-1.0-HiFi.conf`.
  - `BootSequence`:
    - `DAC Oversampling Rate` = `64` (different from Acer/Google `128`)
    - `Headset Mic Switch` = `off`
    - `BIQ Path Select` = `ADC`
    - `BIQ Coefficients` = all zeros
    - `Mic Volume` = `255`
- Dependencies: Requires BIQ controls and custom HiFi overlay file.
- Integration role: Establishes safe/default BIQ baseline at boot; runtime mic enable then applies tuned coefficients from the `-HiFi` overlay.
- Risks: Boot-time zeros plus runtime enable sequencing must stay consistent; wrong path select (`ADC`) would invalidate intended filtering path.
- Study notes: Clear two-phase DSP strategy: neutral at boot, tuned when Mic device is enabled.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/avs/avs_nau8825/avs_nau8825-HiFi.conf`
- Purpose: Common HiFi device map for NAU8825 on Intel AVS; shared by multiple board profiles.
- Important symbols/config:
  - `SectionDevice."Headphones"`:
    - `PlaybackPCM "hw:${CardId},1"`
    - `JackControl "Headphone Jack"`
    - Enable/disable toggles `Headphone Jack Switch`.
  - `SectionDevice."Mic"`:
    - `CapturePCM "hw:${CardId},1"`
    - `CaptureCTL "Mic"`
    - `JackControl "Headset Mic Jack"`
    - Enable/disable toggles `Headset Mic Switch`.
- Dependencies: Requires ALSA card exposing PCM device `1` for both playback/capture and named jack/mic controls.
- Integration role: Shared baseline routing and jack-gated switch behavior; board files layer boot defaults and optional DSP tuning on top.
- Risks: Hardcoded PCM index `1` can fail if card topology changes; jack-control naming must match kernel driver export exactly.
- Study notes: This is the reusable core; board `.conf` files mostly differ in `BootSequence` and optional Mic DSP customization.

