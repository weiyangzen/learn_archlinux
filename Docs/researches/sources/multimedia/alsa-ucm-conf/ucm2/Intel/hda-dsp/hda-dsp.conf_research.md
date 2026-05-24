# Research: sources/multimedia/alsa-ucm-conf/ucm2/Intel/hda-dsp/hda-dsp.conf

Source group: `group-022956-161c5da9d3df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/hda-dsp/Hdmi1.conf`

- **Purpose**: Defines UCM2 device `HDMI1` for stereo playback on Intel cAVS in HDA mode.
- **Important symbols/config**:
  - `SectionDevice."HDMI1"` with comment `"HDMI/Display Port 1 Stereo"`.
  - `PlaybackPriority 300` (selection order among playback devices).
  - `PlaybackPCM "hw:${CardId},10"` (binds to ALSA PCM device 10).
  - Conditional `If.1` with `Type ControlExists` on jack control name variant:
    - probes `HDMI/DP,pcm=17 Jack`
    - falls back to `HDMI/DP, pcm=17 Jack` (space variant).
- **Dependencies**:
  - ALSA UCM2 parser (`Syntax 3` defined upstream).
  - Kernel/driver-exposed mixer controls with exact jack names.
  - `${CardId}` substitution from parent card context.
- **Integration role**:
  - Included by `HiFi.conf`; contributes HDMI output route as an optional playback endpoint.
- **Risks**:
  - Fragile string matching on control names; unexpected naming breaks jack detection.
  - Fixed PCM index (`10`) assumes stable card topology.
- **Study notes**:
  - The dual-name jack handling suggests historical control-name inconsistency across driver versions/platforms.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/hda-dsp/Hdmi2.conf`

- **Purpose**: Defines UCM2 device `HDMI2` for second HDMI/DP stereo playback path.
- **Important symbols/config**:
  - `SectionDevice."HDMI2"`.
  - `PlaybackPriority 400` (higher than HDMI1 and analog devices in this profile).
  - `PlaybackPCM "hw:${CardId},11"`.
  - Conditional jack control resolution between:
    - `HDMI/DP,pcm=18 Jack`
    - `HDMI/DP, pcm=18 Jack`.
- **Dependencies**:
  - Same dependency class as `Hdmi1.conf` (UCM parser, control names, `${CardId}`).
- **Integration role**:
  - Included by `HiFi.conf`; exposes another digital output choice.
- **Risks**:
  - Same control-name brittleness and fixed PCM index assumptions.
  - Priority ordering may affect auto-selection behavior when multiple sinks are present.
- **Study notes**:
  - Priority `400` vs HDMI1 `300` implies preferred ordering policy for HDMI2 over HDMI1 in this profile.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/hda-dsp/HiFi.conf`

- **Purpose**: Main `HiFi` verb for this card profile; defines analog playback/capture devices and includes HDMI devices.
- **Important symbols/config**:
  - `SectionVerb`:
    - `EnableSequence` sets `mch_cap_out mo mch_cap_in mi Switch` to `1`.
    - `TQ "HiFi"`.
  - `SectionDevice."Headphones"`:
    - conflicts with `"Speaker"`.
    - enables headphone switch, disables speaker switch.
    - playback on `hw:${CardId},7`; jack-aware with `JackControl "Front Headphone Jack"` and `JackHWMute "Speaker"`.
  - `SectionDevice."Speaker"`:
    - conflicts with `"Headphones"`.
    - inverse switch logic; playback also on PCM 7.
  - `SectionDevice."Headset"` (capture):
    - conflicts with `"Mic"`.
    - sets `media0_out mo codec0_in mi Switch` and captures on PCM 7.
  - `SectionDevice."Mic"` (digital mic):
    - conflicts with `"Headset"`.
    - sets `mch_cap_out mo mch_cap_in mi Switch` and captures on PCM 13.
  - Includes:
    - `Include.hdmi1.File "/Intel/hda-dsp/Hdmi1.conf"`
    - `Include.hdmi2.File "/Intel/hda-dsp/Hdmi2.conf"`.
- **Dependencies**:
  - Mixer elements/switches must exist with exact names (`Headphone Playback Switch`, `Speaker Playback Switch`, etc.).
  - Shared PCM device model (playback/capture on PCM 7 for analog codec path, PCM 13 for DMIC).
- **Integration role**:
  - Core use-case behavior file consumed by `hda-dsp.conf` `SectionUseCase."HiFi"`.
  - Central point coordinating analog routing + HDMI extensions.
- **Risks**:
  - Tight coupling to specific control names and topology.
  - `ConflictingDevice` correctness is critical; wrong conflicts can block valid simultaneous paths.
  - Repeated switch forcing in sequences can override user mixer state unexpectedly.
- **Study notes**:
  - Device priorities establish default preference: Headphones(200) > Speaker(100) for playback; Headset(200) > Mic(100) for capture.
  - Useful example of UCM conflict modeling and jack-driven speaker mute behavior.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/hda-dsp/hda-dsp.conf`

- **Purpose**: Top-level UCM profile entry for Intel cAVS HDA/DMIC mode; declares syntax, use case, and card defaults.
- **Important symbols/config**:
  - `Syntax 3`.
  - `SectionUseCase."HiFi"` -> `File "/Intel/hda-dsp/HiFi.conf"`.
  - `SectionDefaults` initializes key switches:
    - `Master Playback Switch` = 1
    - `codec0_out mo media0_in mi Switch` = 1
    - `media0_out mo codec0_in mi Switch` = 1
    - `mch_cap_out mo mch_cap_in mi Switch` = 1
- **Dependencies**:
  - Requires `HiFi.conf` path resolution within UCM directory layout.
  - Depends on existence of all default `cset` controls at init time.
- **Integration role**:
  - Entry-point file loaded by ALSA UCM for this card/profile; wires the HiFi use case into runtime selection.
- **Risks**:
  - Default `cset` failures on unsupported hardware variants can degrade init behavior.
  - Global default enabling may conflict with board-specific power/routing expectations.
- **Study notes**:
  - This file is minimal by design: profile declaration + baseline mixer state, with most behavior delegated to `HiFi.conf`.

