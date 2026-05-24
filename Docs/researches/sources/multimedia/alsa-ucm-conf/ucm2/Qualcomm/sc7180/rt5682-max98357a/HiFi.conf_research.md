# Research: sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sc7180/rt5682-max98357a/HiFi.conf

Source group: `group-023003-989e9b2256a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sc7180/rt5682-max98357a/HiFi.conf`

- **Purpose**
  - Defines the `HiFi` UCM verb and device-level routing/policy for playback/capture on SC7180 with RT/ALC5682 codec + MAX98357A amp path.
- **Important symbols/config**
  - `SectionVerb` sets `TQ "HiFi"`.
  - Playback devices:
    - `Speaker`: `PlaybackPCM "hw:${CardId},1"`, stereo, priority `100`, mixer/volume controls on `Speaker`.
    - `Headphones`: `PlaybackPCM "hw:${CardId},0"`, priority `200`, explicit `EnableSequence`/`DisableSequence` for HP and DAC mix switches.
  - Capture devices:
    - `Mic` (internal): `CapturePCM "hw:${CardId},0"`, priority `100`, routes via ADC2 path, conflicts with `Headset`.
    - `Headset`: `CapturePCM "hw:${CardId},0"`, priority `200`, routes via ADC1 path.
- **Dependencies**
  - ALSA UCM2 parser (`Syntax 4` is in top-level file), ALSA control names must exactly match kernel codec driver controls.
  - Relies on `${CardId}` substitution from UCM runtime.
- **Integration role**
  - Core per-use-case routing file referenced by the card profile; drives device selection behavior via priorities and conflict rules.
- **Risks**
  - Control-name fragility: any kernel/driver rename breaks sequences silently at runtime.
  - Asymmetric conflict declaration (`Mic` conflicts with `Headset`, but not shown inversely) may rely on UCM conflict resolution behavior.
  - Comment says `ALC5682` while path/profile uses `rt5682`; potential documentation mismatch.
- **Study notes**
  - Verify PCM node mapping (`hw:X,0` vs `hw:X,1`) against actual SoC machine driver DAI links.
  - Check whether `IF1 01 ADC Swap Mux` values (`1` internal, `2` headset) are codec-specific enums documented in driver.

### `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sc7180/rt5682-max98357a/init.conf`

- **Purpose**
  - Boot-time baseline mixer initialization to known-safe defaults before any verb/device enable actions.
- **Important symbols/config**
  - `BootSequence` disables headphone playback path switches.
  - Prepares headset mic chain (`STO1 ADC Capture Switch on`, `RECMIX1L CBJ Switch 1`, `CBJ Boost Volume 3`) while leaving ADC1 route switches off.
  - Sets internal mic swap mux to internal setting (`IF1 01 ADC Swap Mux 1`) and keeps ADC2 route switches off.
- **Dependencies**
  - Included by top-level card file; depends on exact ALSA control names exposed by codec/machine driver.
- **Integration role**
  - Prevents stale mixer state across boots/session starts; ensures later `EnableSequence` actions in `HiFi.conf` are incremental and deterministic.
- **Risks**
  - Mixed use of control naming (`Stereo1 ADC L Mux` here vs `Stereo1 ADC L1/L2 Mux` elsewhere) could indicate variant-specific controls or a potential mismatch.
  - Nonzero default boost (`CBJ Boost Volume 3`) may raise noise floor if headset path is accidentally opened.
- **Study notes**
  - Confirm this sequence executes once at card init (not per-stream) in target distro’s UCM loader behavior.
  - Validate whether all `cset` writes succeed on real hardware with `alsactl`/UCM debug logs.

### `sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/sc7180/rt5682-max98357a/sc7180-rt5682-max98357a-1mic.conf`

- **Purpose**
  - Top-level UCM card profile for “single microphone” SC7180 RT5682/MAX98357A card.
- **Important symbols/config**
  - `Syntax 4` (UCM2 syntax level).
  - Declares `SectionUseCase."HiFi"` pointing to `/Qualcomm/sc7180/rt5682-max98357a/HiFi.conf`.
  - Includes shared libs:
    - `/lib/card-init.conf`
    - `/lib/ctl-remap.conf`
    - board-specific `/Qualcomm/sc7180/rt5682-max98357a/init.conf`
- **Dependencies**
  - File layout in ALSA UCM search paths; shared include files must exist and be compatible with this card.
- **Integration role**
  - Entry point loaded by ALSA/PulseAudio/PipeWire session managers to discover verbs/devices and initialization includes.
- **Risks**
  - Absolute-style UCM include paths assume standard installation tree; packaging/layout deviations can break loading.
  - “1mic” naming should match hardware SKU; wrong profile selection can expose invalid controls/routing.
- **Study notes**
  - Confirm how the card name in kernel maps to this profile filename for automatic selection.
  - Inspect included `ctl-remap.conf` behavior when debugging mixer element naming seen by user-space.

