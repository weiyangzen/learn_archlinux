# Research: sources/multimedia/alsa-ucm-conf/ucm2/IO-Boards/Toradex/apalis/eval-HiFi.conf

Source group: `group-022928-a03e7a2b1168`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/IO-Boards/Toradex/apalis/eval-HiFi.conf`

### Purpose
Defines the `HiFi` device-level behavior for Toradex Apalis eval board audio, specifically a `Headphones` output path in ALSA UCM2.

### Important symbols / configuration
- `SectionDevice."Headphones"`: declares a UCM device named `Headphones`.
- `EnableSequence`:  
  - `cset "name='Headphone Switch' on"` enables headphone path.
- `DisableSequence`:  
  - `cset "name='Headphone Switch' off"` disables headphone path.
- `Value` mappings:
  - `PlaybackPCM "hw:${CardId}"`: routes playback to current card ID.
  - `PlaybackVolume "Headphone Volume"`: ties logical volume to mixer control.
  - `PlaybackSwitch "Headphone Switch"`: ties logical mute/switch to mixer control.

### Dependencies
- ALSA UCM2 parser and syntax support for `SectionDevice`, sequences, and `Value`.
- Mixer controls must exist on target card:
  - `Headphone Switch`
  - `Headphone Volume`
- `${CardId}` must be provided by UCM runtime context.

### Integration role
This file is referenced by the board-level use case file (`eval.conf`) as the `HiFi` use case definition. It provides the actionable per-device control logic used when clients select the HiFi profile and headphones device.

### Risks
- Hard-coded control names can break if kernel/ASoC driver exposes different mixer names.
- Only a headphones device is defined; no alternate outputs/inputs in this snippet.
- `hw:${CardId}` assumes direct hardware PCM usage and may bypass higher-level plugin expectations depending on system policy.

### Study notes
- Good example of minimal UCM device mapping: switch on/off sequences plus `Value` abstraction.
- Check matching control names with `amixer controls`/`amixer scontrols` on real hardware when debugging.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/IO-Boards/Toradex/apalis/eval.conf`

### Purpose
Top-level UCM2 profile entry for Toradex Apalis eval board, declaring syntax version, available use case(s), and boot-time mixer initialization.

### Important symbols / configuration
- `Syntax 4`: requires UCM syntax version 4 parsing.
- `SectionUseCase."HiFi"`:
  - `File "/IO-Boards/Toradex/apalis/eval-HiFi.conf"` includes the HiFi device config.
  - `Comment "Default"` marks this use case as default-labeled.
- `BootSequence`:
  - `cset "name='Headphone Volume' 50%"` initializes headphone volume at boot/profile load.

### Dependencies
- Depends on presence and readability of `/IO-Boards/Toradex/apalis/eval-HiFi.conf`.
- Depends on mixer control `Headphone Volume` existing and accepting percent assignment.
- ALSA UCM loader must support `Syntax 4` and `BootSequence`.

### Integration role
Acts as the entry-point manifest for this board’s UCM profile: it wires the `HiFi` use case file into ALSA policy and applies an initial safe/default volume state.

### Risks
- If included file path changes or is missing, `HiFi` use case load fails.
- Boot-time forced `50%` volume may conflict with distro/user policy or perceived loudness safety expectations.
- Single-use-case design may be insufficient for boards with multiple codec routes.

### Study notes
- Demonstrates UCM layering pattern: small top-level selector (`eval.conf`) + detailed per-use-case file.
- Boot sequences are useful for deterministic startup state but should be reviewed for policy impact.

