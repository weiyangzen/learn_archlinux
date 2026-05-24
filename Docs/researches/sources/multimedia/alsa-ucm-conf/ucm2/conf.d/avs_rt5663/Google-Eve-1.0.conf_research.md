# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/avs_rt5663/Google-Eve-1.0.conf

Source group: `group-023143-d8b9437e23e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/avs_rt5663/Google-Eve-1.0.conf`

- **Purpose**
  - Top-level ALSA UCM2 machine profile for Google Eve + `avs_rt5663`.
  - Declares one use case (`HiFi`) and applies baseline mixer state at boot.

- **Important symbols/config**
  - `Syntax 6`: uses UCM syntax version 6.
  - `SectionUseCase."HiFi"` → delegates detailed route/verbs to:
    - `/Intel/avs/avs_rt5663/Google-Eve-1.0-HiFi.conf`
  - `BootSequence` sets initial codec controls via `cset`, including:
    - Playback volume (`Headphone Playback Volume` = `16`)
    - Mic path safety/defaults (`Headset Mic Switch off`, `ADC Capture Volume 35`)
    - ADC/DAC path muxing (`DAC L/R Mux`, `STO1 DAC MIX*` switches on)

- **Dependencies**
  - ALSA UCM loader and compatible kernel/ASoC control namespace.
  - Existence of all referenced kcontrol names on the target RT5663/AVS topology.
  - Presence of included HiFi file at the exact path.

- **Integration role**
  - Acts as board-specific entry point that selects the HiFi profile and enforces sane startup audio routing before user-space policy starts.

- **Risks**
  - Hardcoded control names/values can break if topology or driver control names change.
  - Fixed gain values may be too loud/quiet across hardware revisions.
  - Boot-time forced routing may conflict with later policy daemons if assumptions differ.

- **Study notes**
  - Compare with the referenced `*-HiFi.conf` to see full playback/capture device graph.
  - Validate controls with `amixer scontrols`/`cget` on target hardware.
  - Check whether boot defaults are idempotent and safe across suspend/resume paths.

---

### `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/avs_rt5663/HP-Soraka-1.0.conf`

- **Purpose**
  - Board profile for HP Soraka + `avs_rt5663`, exposing a `HiFi` use case and minimal boot initialization.

- **Important symbols/config**
  - `Syntax 6`.
  - `SectionUseCase."HiFi"` → `/Intel/avs/avs_rt5663/HP-Soraka-1.0-HiFi.conf`.
  - `BootSequence` is shorter than Eve:
    - Disables jack/mic switches (`Headphone Jack Switch off`, `Headset Mic Switch off`)
    - Sets headphone volume (`16`)
    - Enables ADC mix input (`STO1 ADC MIXL ADC1 Switch on`)

- **Dependencies**
  - Same UCM2 + AVS/RT5663 control-name dependency model.
  - Included HiFi file must exist and define detailed behavior.

- **Integration role**
  - Provides Soraka-specific startup mixer state; likely relies more on included HiFi file/policy for full routing than the Eve profile does.

- **Risks**
  - Even more sensitive to external config because boot sequence is minimal.
  - Control-name drift or missing controls causes partial init/failures.
  - Jack switch default-off could hide output until later policy toggles it.

- **Study notes**
  - Diff against Google Eve profile to identify board-specific audio assumptions.
  - Inspect Soraka HiFi include for missing DAC/mux setup present in Eve boot sequence.
  - Runtime-test boot, plug/unplug headset, and first-playback behavior.

