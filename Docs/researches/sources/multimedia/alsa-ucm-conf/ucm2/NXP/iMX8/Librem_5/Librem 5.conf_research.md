# Research: sources/multimedia/alsa-ucm-conf/ucm2/NXP/iMX8/Librem_5/Librem 5.conf

Source group: `group-022983-1448807ef1ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/multimedia/alsa-ucm-conf/ucm2/NXP/iMX8/Librem_5/HiFi.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/NXP/iMX8/Librem_5/HiFi.conf)
- **Purpose:** Defines the `HiFi` UCM verb’s runtime device behavior for Librem 5 audio routing (playback and capture paths) via ALSA control sequences.
- **Key symbols/config:** `SectionVerb` (`EnableSequence: disdevall ""`, `Value.TQ "HiFi"`), device blocks (`Handset`, `Speaker`, `Headphones`, `Mic`, `Headset`), `ConflictingDevice`, `EnableSequence`/`DisableSequence`, `PlaybackPriority`/`CapturePriority`, mixer/control bindings (`PlaybackVolume`, `CaptureVolume`, `JackControl`, `PlaybackPCM/CapturePCM hw:${CardId}`).
- **Routing intent:**  
  - `Handset` and `Speaker` both use speaker path but differ in channel/boost setup (`Speaker Boost Volume` 2 vs 6, L/R swap and mono mix handling).  
  - `Headphones` enables headphone switch + unmute PGAs; highest playback priority (`1000`).  
  - `Mic` uses digital input mode and ADC swap; `Headset` uses analog mode with right-side mix/capture switches.
- **Dependencies:** ALSA UCM2 parser + kernel codec controls with exact control names (`cset "name='...'"`). Also depends on jack reporting for `"Headphones Jack"` and valid `${CardId}` substitution.
- **Integration role:** This file is the active use-case implementation loaded from the card-level config; policy engines select device sections using priorities/conflicts and apply cset sequences.
- **Risks/edge cases:**  
  - Control-name fragility: any kernel/codec naming mismatch breaks route activation.  
  - `Headphones` disable line uses `off off` (space) vs comma form used elsewhere (`off,off`), potentially parse/behavior inconsistency depending on control syntax tolerance.  
  - Shared jack control for headphone output and headset mic can cause ambiguous state handling if jack semantics differ from assumptions.
- **Study notes:** Priority values imply intended default preference (`Headphones` > `Speaker` > `Handset`; `Mic` > `Headset` for capture). ConflictingDevice sets mutual exclusion, so understanding policy daemon selection logic is important for real behavior.

### [sources/multimedia/alsa-ucm-conf/ucm2/NXP/iMX8/Librem_5/Librem 5.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/NXP/iMX8/Librem_5/Librem%205.conf)
- **Purpose:** Top-level UCM card profile for Librem 5; declares syntax version, exports `HiFi` use case, and applies baseline mixer state at boot.
- **Key symbols/config:** `Syntax 2`; `SectionUseCase."HiFi" { File "HiFi.conf"; Comment "Default" }`; `BootSequence` with initial `cset` values for playback volume, input mixer/source gating, and speaker PGA defaults.
- **Dependencies:** Requires UCM2 support and the referenced `HiFi.conf` in the same profile directory. Boot control names must exist in driver-exposed ALSA kcontrols.
- **Integration role:** Entry point that UCM loads first; `BootSequence` establishes safe/default routing, then `HiFi.conf` handles per-device transitions during runtime.
- **Risks/edge cases:**  
  - Boot sequence hard-codes many signal-path toggles; hardware/driver changes can silently invalidate assumptions.  
  - Sets `Digital Playback Volume` to `100,100` immediately, so actual loudness safety depends on downstream gain staging.
- **Study notes:** This file is policy scaffolding; most behavior complexity is intentionally delegated to `HiFi.conf`. When debugging route issues, confirm boot state first, then device section transitions.

