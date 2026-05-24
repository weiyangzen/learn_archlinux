# Research: sources/multimedia/alsa-ucm-conf/ucm2/NXP/iMX8/Librem_5_Devkit/Librem 5 Devkit.conf

Source group: `group-022984-1fa3ee82a719`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/NXP/iMX8/Librem_5_Devkit/HiFi.conf`

### Purpose
Defines the ALSA UCM2 `HiFi` use-case behavior for Librem 5 Devkit audio on i.MX8: global codec/card init (`SectionVerb`) plus two mutually exclusive endpoint profiles (`Handset`, `Headset`).

### Important symbols / configuration
- `SectionVerb.EnableSequence` initializes baseline mixer state:
  - Routes digital input via `Digital Input Mux = I2S`.
  - Sets playback gain (`PCM Playback Volume 144`).
  - Disables/sets several control features (`AVC`, ZC switches, capture attenuation).
  - Configures capture path (`Capture Mux MIX_IN`, capture switch/volume on).
- `SectionVerb.DisableSequence` mutes playback (`PCM Playback Volume 0`).
- `SectionDevice."Handset"`:
  - `ConflictingDevice ["Headset"]`.
  - Mic routed to `Input 2`, enables lineout playback, sets lineout/mic volumes.
  - `Value` maps UCM playback/capture PCM to `hw:${CardId}`, defines playback mixer controls and high priority `1000`.
- `SectionDevice."Headset"`:
  - `ConflictingDevice ["Handset"]`.
  - Mic routed to `Input 1`, headphone path from DAC, sets headphone volume/switch.
  - `Value` includes `JackControl "Headphones Jack"` and lower priority `700`.

### Dependencies
- ALSA UCM2 parser (`Syntax 2` is declared in parent file).
- ALSA control names must match actual kernel codec driver controls exactly (e.g., `Mic Mux MUX`, `Headphone Mux`).
- Uses `${CardId}` substitution from UCM runtime context.

### Integration role
- Acts as the concrete per-device policy file loaded by the Librem 5 Devkit use-case entry.
- Guides higher-level audio policy (PulseAudio/PipeWire via ALSA UCM) for route selection, mixer setup, and jack-aware headset behavior.

### Risks
- Hardcoded mixer values (e.g., `PCM 144`, `Headphone 63`) may clip, distort, or be unsafe across hardware revisions.
- If any control name diverges from driver exposure, route activation can fail silently or partially.
- Priority design (`Handset` > `Headset`) may cause non-intuitive default route selection unless jack detection overrides correctly.
- Disabling only subsets of controls in `DisableSequence` may leave residual state across profile switches.

### Study notes
- Verify control-name compatibility against `amixer controls` on target hardware.
- Check how `JackControl` is consumed in the active session manager (WirePlumber/Pulse policy).
- Compare with sibling i.MX8 UCM profiles to understand volume-scale conventions and routing patterns.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/NXP/iMX8/Librem_5_Devkit/Librem 5 Devkit.conf`

### Purpose
Top-level UCM2 descriptor for the Librem 5 Devkit card; declares available use-cases and links `HiFi` to its implementation file.

### Important symbols / configuration
- `Syntax 2`: selects UCM v2 syntax/semantics.
- `SectionUseCase."HiFi" { File "HiFi.conf" }`: registers one use-case and delegates behavior to `HiFi.conf`.

### Dependencies
- Relative file dependency on `HiFi.conf` in same directory.
- Requires ALSA UCM loader to locate this card directory by card name/ID mapping.

### Integration role
- Entry point ALSA UCM reads first for this device; without it, `HiFi.conf` is not discoverable as a use-case.

### Risks
- File naming/card matching issues can prevent UCM profile loading entirely.
- Only one use-case is exposed; no fallback/alt scenarios (e.g., voice-call-specific) in this descriptor.

### Study notes
- Confirm directory/card-name mapping in upstream `alsa-ucm-conf` conventions and runtime logs (`alsa-lib` UCM trace).
- If extending behavior, additional `SectionUseCase` blocks would be added here, each with separate policy files.

