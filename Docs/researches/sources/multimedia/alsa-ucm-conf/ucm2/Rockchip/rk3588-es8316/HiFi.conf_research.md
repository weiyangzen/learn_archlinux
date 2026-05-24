# Research: sources/multimedia/alsa-ucm-conf/ucm2/Rockchip/rk3588-es8316/HiFi.conf

Source group: `group-023015-33d120f5b25d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Rockchip/rk3588-es8316/HiFi.conf`

- **Purpose**
  - Defines UCM device-level behavior for the `HiFi` use case on RK3588 + ES8316, specifically output (`Headphones`) and input (`Headset`) routing.

- **Important symbols / configuration**
  - `SectionDevice."Headphones"`:
    - `EnableSequence`: sets `Playback Polarity` to `Normal`.
    - `DisableSequence`: sets `Playback Polarity` to `R Invert`.
    - `Value`: playback metadata (`PlaybackPriority 200`, `PlaybackPCM "hw:${CardId}"`, mixer/master elems, `JackControl "Headphones Jack"`).
  - `SectionDevice."Headset"`:
    - `EnableSequence`: routes differential and headphone muxes to `lin2-rin2`.
    - `DisableSequence`: restores muxes to `lin1-rin1`.
    - `Value`: capture metadata (`CapturePriority 200`, `CapturePCM "hw:${CardId}"`, `CaptureMixerElem "ADC PGA Gain"`, `CaptureMasterElem "ADC"`).

- **Dependencies**
  - ALSA UCM v3 parser and `cset` control execution.
  - Kernel codec controls must expose all referenced control names (`Playback Polarity`, mux controls, mixer/master elems, jack control).
  - `${CardId}` must resolve to the active ALSA card.

- **Integration role**
  - Loaded by the parent card config’s `HiFi` use case.
  - Provides per-device enable/disable routing and policy hints used by ALSA userspace (e.g., selecting playback/capture endpoints and priorities).

- **Risks**
  - Hard-coded control names are fragile across codec driver/control-name changes.
  - Asymmetric polarity handling (`Normal` on enable, `R Invert` on disable) may be surprising and could cause channel-phase issues if assumptions differ.
  - Capture path assumes headset mic on `IN2`; hardware variants wired differently may fail or record wrong source.

- **Study notes**
  - Verify actual mixer/control map with `amixer controls` on target hardware.
  - Confirm whether disable-time `R Invert` is intentional board quirk handling or potential misconfiguration.
  - Check interaction between `Headset` mux changes and headphone playback path when both are active.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Rockchip/rk3588-es8316/rk3588-es8316.conf`

- **Purpose**
  - Top-level UCM profile for the RK3588-ES8316 card.
  - Declares syntax, exposes `HiFi` use case, and sets boot-time baseline mixer/ADC/DAC state.

- **Important symbols / configuration**
  - `Syntax 3`: requires UCM syntax version 3.
  - `SectionUseCase."HiFi"`:
    - `File "/Rockchip/rk3588-es8316/HiFi.conf"`.
    - Comment indicates music playback-oriented profile.
  - `BootSequence`:
    - Playback gain staging: headphone volume `3`, headphone mixer volume `11`, DAC volume `192`.
    - Capture staging: ALC off, ADC volume `192`, ADC PGA gain `7` (+16 dB comment).
    - DAC-to-headphone switch routing enabled for left/right mixers.

- **Dependencies**
  - Depends on `HiFi.conf` path correctness and parser support for `Syntax 3`.
  - Requires ES8316 control names to match exactly (`Headphone Playback Volume`, `ALC Capture Switch`, etc.).
  - Assumes numeric control values map to expected dB levels as commented.

- **Integration role**
  - Entry point UCM card file: binds use-case file and establishes default hardware state at profile initialization.
  - Boot sequence ensures deterministic startup routing/gain before device-specific actions in `HiFi.conf`.

- **Risks**
  - Numeric control values are hardware/driver-specific; wrong mappings can cause clipping, low volume, or noise.
  - Disabling ALC and using fixed PGA gain may increase susceptibility to input clipping in loud environments.
  - If any control is absent/renamed, boot sequence can partially fail and leave inconsistent audio state.

- **Study notes**
  - Validate dB mapping comments against codec driver TLV metadata.
  - Test cold-boot and profile-switch behavior to ensure boot controls are always applied as intended.
  - Confirm `HiFi.conf` absolute UCM path resolution behavior in target distro’s ALSA setup.

