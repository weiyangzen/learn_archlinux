# Research: sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sdm845/Lenovo-YOGA-C630-13Q50.conf

Source group: `group-023005-c977c59f01f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sdm845/HDMI.conf`
- **Purpose**: Defines an ALSA UCM verb/device profile for HDMI playback on DB845c, with minimal routing toggles.
- **Important symbols/configuration**:
  - `SectionVerb.EnableSequence/DisableSequence` toggles `QUAT_MI2S_RX Audio Mixer MultiMedia1` between `1/0`.
  - `Value.TQ "HiFi"` marks the verb quality.
  - `SectionDevice."HDMI"` sets `PlaybackPCM "hw:${CardId}"` and `PlaybackPriority 200`.
- **Dependencies**:
  - ALSA UCM parser and card-specific mixer control names (`cset ...`).
  - Runtime substitution of `${CardId}`.
- **Integration role**:
  - Used as the `HDMI` use case by the top-level `sdm845.conf`.
  - Provides a digital-output path alternative to speaker-oriented HiFi paths.
- **Risks**:
  - Mixer control name is hardware/driver-specific; mismatch breaks enable/disable silently at runtime.
  - `PlaybackPCM` without explicit device index assumes the default hardware node mapping is stable.
- **Study notes**:
  - Compare with machine driver controls on target kernel to confirm `QUAT_MI2S_RX...` naming.
  - Validate whether HDMI needs additional jack/hotplug controls not modeled here.

### `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sdm845/HiFi-MM1.conf`
- **Purpose**: Rich HiFi profile for Lenovo Yoga C630 (SDM845) supporting speaker, headphones, and mic with MM1/MM2/MM3 routing.
- **Important symbols/configuration**:
  - Verb enable sets:
    - `SLIMBUS_0_RX Audio Mixer MultiMedia1` = `1`
    - `SLIMBUS_1_RX Audio Mixer MultiMedia3` = `1`
    - `MultiMedia2 Mixer SLIMBUS_0_TX` = `1`
  - Includes codec/amp defaults:
    - `/codecs/wcd934x/DefaultEnableSeq.conf`
    - `/codecs/wsa881x/DefaultEnableSeq.conf`
    - `/codecs/wcd934x/DefaultDisableSeq.conf` with `Before.DisableSequence "0"`.
  - Devices:
    - `Speaker`: PCM `hw:${CardId},0`, mixer element `Speaker`.
    - `Headphones`: PCM `hw:${CardId},2`, mixer element `HP`, `JackControl "Headphone Jack"`.
    - `Mic`: capture PCM `hw:${CardId},1`, mixer elem `ADC2`, extra disable `AMIC MUX0 ZERO`.
- **Dependencies**:
  - External include files for WCD934x and WSA881x sequences.
  - Specific PCM subdevice numbering and control element names.
- **Integration role**:
  - Referenced by `Lenovo-YOGA-C630-13Q50.conf` as its `HiFi` use case.
  - Encodes board-specific path graph and priorities for playback/capture endpoint selection.
- **Risks**:
  - Heavy dependence on include files; missing/changed codec configs can partially break paths.
  - Fixed PCM indices (`0/1/2`) may diverge across kernel/UCM revisions.
  - Priority model (`Headphones` 200 > `Speaker` 100) assumes policy layer honors UCM priorities consistently.
- **Study notes**:
  - Map MM stream IDs (`MultiMedia1/2/3`) to platform DSP/AFE routing docs.
  - Verify `AMIC MUX0` reset intent to avoid residual mic path state after device disable.

### `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sdm845/HiFi.conf`
- **Purpose**: Simpler DB845c HiFi profile focused on speaker playback path.
- **Important symbols/configuration**:
  - Verb enable/disable toggles `SLIMBUS_0_RX Audio Mixer MultiMedia2`.
  - Includes same default codec/amp init/teardown pattern as MM1 profile (`wcd934x`, `wsa881x`).
  - `SectionDevice."Speaker"`:
    - PCM `hw:${CardId},1`
    - `PlaybackVolume "RX2 Digital Volume"`
    - Includes speaker enable/disable sequences for both codecs.
- **Dependencies**:
  - WCD934x/WSA881x include files and exact control naming.
  - Validity of PCM device `,1` and RX2 volume control on DB845c stack.
- **Integration role**:
  - Primary `HiFi` use case for generic SDM845 board config (`sdm845.conf`).
  - Acts as baseline non-HDMI playback path.
- **Risks**:
  - Single-device definition limits endpoint flexibility (no explicit headphone/mic here).
  - Control naming or PCM index drift can produce no-audio or wrong-path output.
- **Study notes**:
  - Contrast with `HiFi-MM1.conf` to understand board-specific endpoint richness vs baseline profile.
  - Confirm whether jack/device switching is handled elsewhere for DB845c.

### `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sdm845/Lenovo-YOGA-C630-13Q50.conf`
- **Purpose**: Card-level UCM entrypoint for Lenovo Yoga C630, wiring the board to its HiFi profile and init includes.
- **Important symbols/configuration**:
  - `Syntax 4` (newer UCM syntax than `sdm845.conf`).
  - `SectionUseCase."HiFi"` -> `/Qualcomm/sdm845/HiFi-MM1.conf`.
  - Global includes:
    - `/lib/card-init.conf`
    - `/lib/ctl-remap.conf`
    - `/codecs/wcd934x/init.conf`
- **Dependencies**:
  - UCM runtime supporting syntax v4.
  - Shared library include files in `/lib` and codec init file availability.
- **Integration role**:
  - Machine-specific top-level dispatcher selecting MM1-style HiFi behavior for this laptop model.
  - Bridges common library init/remap logic with Qualcomm/codec-specific behavior.
- **Risks**:
  - Syntax/version mismatch across distro ALSA-UCM package versions can block parsing.
  - Shared include side effects (control remaps/init) may alter behavior across all use cases.
- **Study notes**:
  - Check what `ctl-remap.conf` rewrites, since it can change visible mixer control names.
  - Validate packaging path layout to ensure include resolution matches deployment filesystem.

### `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sdm845/sdm845.conf`
- **Purpose**: Generic SDM845 card-level UCM entrypoint exposing HiFi and HDMI use cases.
- **Important symbols/configuration**:
  - `Syntax 3`.
  - `SectionUseCase."HiFi"` -> `/Qualcomm/sdm845/HiFi.conf`.
  - `SectionUseCase."HDMI"` -> `/Qualcomm/sdm845/HDMI.conf`.
- **Dependencies**:
  - Availability and correctness of referenced subordinate files.
  - UCM parser compatibility with syntax v3.
- **Integration role**:
  - Central selector for DB845c-class SDM845 boards, routing user-space policy to either analog/speaker HiFi or HDMI output config.
- **Risks**:
  - No explicit global init includes here; assumes child profiles/includes are sufficient.
  - Mixed syntax versions across related files (`Syntax 3` here vs `Syntax 4` in Lenovo file) can complicate maintenance/testing.
- **Study notes**:
  - Compare machine-specific top-level files to identify when platform forks are needed vs shared base.
  - Verify policy manager behavior when both `HiFi` and `HDMI` are available with different device priorities.

