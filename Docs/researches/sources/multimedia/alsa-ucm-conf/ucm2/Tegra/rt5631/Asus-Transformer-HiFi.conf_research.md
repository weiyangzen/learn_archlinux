# Research: sources/multimedia/alsa-ucm-conf/ucm2/Tegra/rt5631/Asus-Transformer-HiFi.conf

Source group: `group-023021-af4631c3b20f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Tegra/rt5631/Asus-Transformer-HiFi.conf`

**Purpose**
Defines the `HiFi` device-level routing controls for RT5631-based ASUS Transformer systems: speaker/headphone playback and internal/external mic capture, including mutual exclusion and jack-aware behavior.

**Important symbols/configuration**
- `SectionDevice."Speaker"`
  - Conflicts with `Headphones`.
  - Enables/disables `Speaker Playback Switch` and `Int Spk Switch`.
  - `PlaybackPCM "hw:${CardId}"`, `PlaybackChannels 2`, `PlaybackPriority 200`, mixer elem `Speaker`.
- `SectionDevice."Headphones"`
  - Conflicts with `Speaker`.
  - Toggles `HP Playback Switch`.
  - `PlaybackPriority 100`, mixer elem `HP`, `JackControl "Headphone Jack"`.
- `SectionDevice."Mic1"` (internal mic)
  - Conflicts with `Mic2`.
  - Toggles `DMIC Capture Switch`, `DMIC Switch`, `Int Mic Switch`.
  - `CapturePriority 200`.
- `SectionDevice."Mic2"` (external mic)
  - Conflicts with `Mic1`.
  - Toggles `Mic Jack Switch`.
  - `CapturePriority 100`, `JackControl "Mic Jack"`.

**Dependencies**
- ALSA UCM syntax/features for `SectionDevice`, `EnableSequence`, `DisableSequence`, `Value`, `ConflictingDevice`.
- Mixer control names must exactly exist in the RT5631 + Tegra card mixer map.
- `${CardId}` substitution from parent UCM context.

**Integration role**
- Serves as the per-use-case device definition file loaded by the parent `Asus-Transformer.conf` `SectionUseCase."HiFi"`.
- Encodes policy: prefer internal speaker/mic by higher priorities, but expose external jack-based alternatives.

**Risks**
- Hardcoded control names are brittle across kernel/driver variants.
- Priority choices (`200` vs `100`) may not match all product expectations.
- Jack-dependent paths (`JackControl`) rely on correct jack detection wiring/events.

**Study notes**
- Good example of UCM conflict arbitration (`ConflictingDevice`) plus default-selection via priority.
- Observe separation: coarse hardware init is in parent boot config; this file is runtime endpoint switching.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Tegra/rt5631/Asus-Transformer.conf`

**Purpose**
Top-level UCM profile for this board family. Initializes codec/mixer state in `BootSequence`, declares syntax version, and maps the `HiFi` use case to its device file.

**Important symbols/configuration**
- `Syntax 4`: selects UCM syntax version.
- `BootSequence [...]`: large one-time baseline mixer setup, including:
  - Initial mute/route guards (`HP Playback Switch off`, `Speaker Playback Switch off`).
  - Core playback/capture gain setup (`PCM Playback Volume 255`, `AXI Capture Volume 23`, etc.).
  - Input path defaults (`DMIC Switch off`, `Mic Jack Switch off`, `Int Mic Switch off`).
  - Output muxing and mixers (`HPL/HPR Mux`, `OUTMIX*`, `SPKMIX*`, `SPOL/SPOR`).
  - Mic mode/boost configuration (`MIC1/2 Mode`, `Boost Volume`).
  - Speaker path enabled baseline (`Int Spk Switch on`).
- `SectionUseCase."HiFi"`
  - Includes `File "/Tegra/rt5631/Asus-Transformer-HiFi.conf"`.

**Dependencies**
- ALSA UCM runtime and parser supporting syntax 4.
- RT5631 control topology: every `cset` name must match actual ALSA controls.
- Relative UCM file layout (`/Tegra/rt5631/...`) must be valid in install tree.

**Integration role**
- Acts as board entrypoint profile.
- Establishes deterministic codec state at boot, then delegates user-facing endpoint switching to the included HiFi device file.

**Risks**
- Very high coupling to specific codec control naming and signal graph.
- Aggressive fixed gain defaults can cause level/clipping/noise issues on hardware variants.
- Boot-time forced switches could conflict with late policy from higher-level audio managers if assumptions differ.

**Study notes**
- Clear two-layer structure: `BootSequence` for baseline electrical/audio routing, included file for dynamic device selection.
- Useful reference for understanding RT5631 path composition (DAC → OUTMIX/SPKMIX → HP/SPK outputs).

