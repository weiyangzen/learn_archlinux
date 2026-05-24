# Research: sources/multimedia/alsa-ucm-conf/ucm2/Intel/kblrt5660/kblrt5660.conf

Source group: `group-022957-51cc9cd8b41b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/Intel/kblrt5660/Hdmi1.conf`
- **Purpose:** Defines UCM `SectionDevice."HDMI1"` for stereo playback over HDMI/DP path 1 on Intel Kaby Lake + RT5660 profile.
- **Important symbols/config:**
  - `PlaybackPriority 200` (device selection ordering vs other playback devices).
  - `PlaybackPCM "hw:${CardId},2"` (maps HDMI1 to PCM device 2).
  - `If.1` + `ControlExists` checks two possible jack control spellings:
    - `"HDMI/DP,pcm=4 Jack"` vs `"HDMI/DP, pcm=4 Jack"`.
- **Dependencies:** ALSA UCM parser, runtime-expanded `${CardId}`, kernel-exposed ALSA controls for HDMI jack detect.
- **Integration role:** One use-case device file loaded by top-level `kblrt5660.conf` (`SectionUseCase."Hdmi1"`).
- **Risks:** If neither jack-control spelling exists, jack detection may not bind; playback may still work but with degraded plug/unplug awareness.
- **Study notes:** The conditional spelling fallback is compatibility glue for control-name differences across driver/kernel variants.

## `sources/multimedia/alsa-ucm-conf/ucm2/Intel/kblrt5660/Hdmi2.conf`
- **Purpose:** Defines UCM `SectionDevice."HDMI2"` for stereo playback over HDMI/DP path 2.
- **Important symbols/config:**
  - `PlaybackPriority 300` (higher than HDMI1; may be preferred when both are valid).
  - `PlaybackPCM "hw:${CardId},3"` (maps HDMI2 to PCM device 3).
  - Conditional jack control name for `pcm=5` with/without space after comma.
- **Dependencies:** Same as HDMI1, but tied to HDMI PCM/jack index 5.
- **Integration role:** Loaded by `kblrt5660.conf` as `SectionUseCase."Hdmi2"`.
- **Risks:** Header comment says “device HDMI1” (copy/paste artifact); operational config is HDMI2, but comment can mislead maintainers.
- **Study notes:** Pattern mirrors `Hdmi1.conf`; only priority, PCM index, and jack-control index change.

## `sources/multimedia/alsa-ucm-conf/ucm2/Intel/kblrt5660/HiFi.conf`
- **Purpose:** Main analog HiFi routing for RT5660 in I2S mode, covering line-out playback (`Line1`) and line-in capture (`Line2`).
- **Important symbols/config:**
  - `LibraryConfig.remap.Config` remaps several control names to `... Capture Volume` variants for compatibility.
  - `SectionDevice."Line1"`:
    - Enable path sets DAC/output volumes, enables codec/media interconnect switches, sets stereo mixer routes, enables line out.
    - `PlaybackPriority 100`, `PlaybackPCM "hw:${CardId}"`, `JackControl "Line Out Jack"`.
  - `SectionDevice."Line2"`:
    - Enable path sets ADC/input boost gains, configures REC mixer channel mapping, enables line in + ADC mix + media/codec path.
    - `CapturePriority 100`, `CapturePCM "hw:${CardId},1"`, `JackControl "Line In Jack"`.
- **Dependencies:** RT5660 codec control names must match exactly; relies on ALSA controls like `codec0_out mo media0_in mi Switch` and jack device `rt5660-jack`.
- **Integration role:** Core `HiFi` use-case file referenced by `kblrt5660.conf`; likely default analog profile for this card.
- **Risks:**
  - Control-name fragility: any kernel/codec naming drift breaks sequences.
  - Disable sequence in `Line1` uses `DAC1 MIXL DAC1`/`DAC1 MIXR DAC1` (without explicit `Switch`) while enable uses `... Switch`; potential mismatch worth validating on target hardware.
  - Aggressive fixed gain values can cause clipping/noise on some boards.
- **Study notes:** This file is the most hardware-specific piece; best validated with `amixer` control dumps and jack plug/unplug tests.

## `sources/multimedia/alsa-ucm-conf/ucm2/Intel/kblrt5660/kblrt5660.conf`
- **Purpose:** Top-level UCM card profile manifest (Syntax 4) wiring use-cases and shared includes.
- **Important symbols/config:**
  - Declares three use-cases:
    - `"HiFi"` -> `/Intel/kblrt5660/HiFi.conf`
    - `"Hdmi1"` -> `/Intel/kblrt5660/Hdmi1.conf`
    - `"Hdmi2"` -> `/Intel/kblrt5660/Hdmi2.conf`
  - Includes shared init/remap libs:
    - `/lib/card-init.conf`
    - `/lib/ctl-remap.conf`
- **Dependencies:** ALSA UCM2 runtime, availability of included library files, and the referenced per-use-case files.
- **Integration role:** Entry point for this card profile; selects and exposes all playback/capture scenarios to user-space audio policy.
- **Risks:** Missing include files or wrong file paths break profile loading entirely; comments are user-facing and should stay accurate for policy/debug clarity.
- **Study notes:** This is orchestration-only; behavior lives in subordinate files and shared library includes.

