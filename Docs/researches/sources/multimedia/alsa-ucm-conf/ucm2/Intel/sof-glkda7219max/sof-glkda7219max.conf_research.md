# Research: sources/multimedia/alsa-ucm-conf/ucm2/Intel/sof-glkda7219max/sof-glkda7219max.conf

Source group: `group-022961-abd3a341d9a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/sof-glkda7219max/Hdmi.conf`

- **Purpose**: Defines HDMI playback endpoints for the `sof-glkda7219max` UCM profile by reusing shared HDA HDMI macros and instantiating three HDMI outputs.
- **Important symbols/config**:
  - `Include.hdmi.File "/codecs/hda/hdmi.conf"`: imports common HDMI macro definitions.
  - `If.hdmi1/2/3` with `Condition { Type AlwaysTrue }`: all three HDMI paths are always exposed.
  - `True.Macro.*.HDMI` blocks:
    - HDMI1: `Number 1`, `Device 5`, `Priority 500`
    - HDMI2: `Number 2`, `Device 6`, `Priority 600`
    - HDMI3: `Number 3`, `Device 7`, `Priority 700`
- **Dependencies**:
  - Shared codec config at `/codecs/hda/hdmi.conf`.
  - ALSA PCM device numbering (`hw:<card>,5/6/7`) must match kernel card topology.
- **Integration role**:
  - Acts as a reusable HDMI sub-config included by `HiFi.conf`.
  - Extends analog-focused HiFi use case with digital HDMI outputs.
- **Risks**:
  - Hardcoded device indices (`5/6/7`) can break on topology/driver changes.
  - `AlwaysTrue` may expose non-functional HDMI ports on some hardware variants.
- **Study notes**:
  - Priority ordering implies HDMI3 > HDMI2 > HDMI1 for selection logic.
  - Macro-based style keeps endpoint definitions compact and consistent across platforms.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/sof-glkda7219max/HiFi.conf`

- **Purpose**: Main HiFi verb device map for playback/capture, covering speaker, headphones, internal mic, headset mic, plus HDMI inclusion.
- **Important symbols/config**:
  - `SectionDevice."Speaker"`:
    - `PlaybackPCM "hw:${CardId}"`, priority `100`
    - toggles `Spk Switch`.
  - `SectionDevice."Headphones"`:
    - `PlaybackPCM "hw:${CardId},1"`, priority `200`
    - `PlaybackMixerElem "Headphone"`, `JackControl "Headphone Jack"`
    - toggles jack/switch controls.
  - `SectionDevice."Mic"`:
    - `CapturePCM "hw:${CardId},99"`, `CaptureChannels 4`, priority `100`.
  - `SectionDevice."Headset"`:
    - `CapturePCM "hw:${CardId},1"`, priority `200`
    - `CaptureMixerElem "Headset Mic"`, `JackControl "Headset Mic Jack"`.
  - `Include.hdmi.File "/Intel/sof-glkda7219max/Hdmi.conf"` appends HDMI devices into same use case.
- **Dependencies**:
  - Kernel-exposed ALSA controls used in `cset` commands (`Spk Switch`, `Headphone Jack Switch`, etc.).
  - Valid PCM nodes `0`, `1`, and `99`.
  - Included HDMI sub-profile.
- **Integration role**:
  - Core per-device routing and mixer-control behavior for the HiFi verb selected in top-level config.
  - Provides both jack-aware user-facing endpoints and internal capture path.
- **Risks**:
  - Control-name mismatch with actual mixer element names causes enable/disable failures.
  - `CapturePCM ... ,99` is platform-specific; missing node disables internal mic path.
  - Commented channel-map/gain hints unresolved tuning decisions.
- **Study notes**:
  - Playback and capture priorities favor external/jack devices (`200`) over internal (`100`).
  - CLI examples at top are useful operational checks for enable-device transitions.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/sof-glkda7219max/sof-glkda7219max.conf`

- **Purpose**: Top-level UCM profile entrypoint for the card; declares syntax version, available use case(s), and codec init include.
- **Important symbols/config**:
  - `Syntax 6`: requires UCM parser compatibility with syntax version 6.
  - `SectionUseCase."HiFi"` -> `File "/Intel/sof-glkda7219max/HiFi.conf"`.
  - `Include.codec-init.File "/codecs/da7219/init.conf"`: codec initialization sequence import.
- **Dependencies**:
  - HiFi use-case file path validity.
  - DA7219 codec init config presence and compatibility.
- **Integration role**:
  - Bridges card identifier (`sof-glkda7219max`) to its functional verb (`HiFi`) and codec bring-up sequence.
  - Entry file ALSA UCM resolves first when this card profile is loaded.
- **Risks**:
  - If codec init or HiFi include paths change, entire profile load can fail.
  - Single-use-case design limits fallback behavior if HiFi path is broken.
- **Study notes**:
  - Clean separation: top-level routing (`*.conf`) vs device behavior (`HiFi.conf`) vs HDMI specialization (`Hdmi.conf`).

