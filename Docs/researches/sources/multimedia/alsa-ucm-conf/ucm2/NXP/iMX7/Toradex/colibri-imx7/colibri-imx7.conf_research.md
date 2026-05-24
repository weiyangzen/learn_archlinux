# Research: sources/multimedia/alsa-ucm-conf/ucm2/NXP/iMX7/Toradex/colibri-imx7/colibri-imx7.conf

Source group: `group-022982-dc8c33e1c2cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/NXP/iMX7/Toradex/colibri-imx7/HiFi.conf`

### Purpose
Defines `HiFi`-mode device-level behavior for Toradex Colibri iMX7 in ALSA UCM2: one playback endpoint (`Headphones`) and one capture endpoint (`Mic`), each with on/off control sequences and mixer mappings.

### Important symbols / configuration
- `SectionDevice."Headphones"`
  - `EnableSequence`: `cset "name='Headphone Playback Switch' on"`
  - `DisableSequence`: `cset "name='Headphone Playback Switch' off"`
  - `Value`:
    - `PlaybackPCM "hw:${CardId}"`
    - `PlaybackSwitch "Headphone Playback Switch"`
    - `PlaybackVolume "Headphone Playback Volume"`
- `SectionDevice."Mic"`
  - `EnableSequence`: `cset "name='Capture Switch' on"`
  - `DisableSequence`: `cset "name='Capture Switch' off"`
  - `Value`:
    - `CapturePCM "hw:${CardId}"`
    - `CaptureVolume "Capture Volume"`
    - `CaptureSwitch "Capture Switch"`

### Dependencies
- ALSA UCM2 parser/semantics.
- Runtime substitution variable `${CardId}`.
- Mixer control names must exactly exist on the target ALSA card:
  - `Headphone Playback Switch`, `Headphone Playback Volume`
  - `Capture Switch`, `Capture Volume`

### Integration role
This file is the device/profile definition loaded by the board-level UCM entry (`colibri-imx7.conf`) for the `HiFi` use case. It provides per-device enable/disable behavior used by policy/session managers and ALSA tools.

### Risks
- Hardcoded control names are brittle across kernel/driver codec naming changes.
- `hw:${CardId}` ties routing to raw hardware PCM; missing/renamed PCM may break open.
- Only basic switch/volume toggles are represented; no explicit mux/path selection is shown.

### Study notes
- Verify control presence via `amixer -c <card> controls`.
- Confirm whether additional board variants need alternate control names.
- Check if policy stack (PipeWire/WirePlumber/PulseAudio) relies on these device labels (`Headphones`, `Mic`).

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/NXP/iMX7/Toradex/colibri-imx7/colibri-imx7.conf`

### Purpose
Top-level UCM2 card config for Colibri iMX7: declares syntax version, registers `HiFi` use case file, and applies boot-time default mixer state.

### Important symbols / configuration
- `Syntax 4` (UCM format version).
- `SectionUseCase."HiFi"`
  - `File "/NXP/iMX7/Toradex/colibri-imx7/HiFi.conf"`
  - `Comment "Default"`
- `BootSequence` sets initial controls:
  - `Headphone Playback Switch` = `on`
  - `Headphone Playback Volume` = `114`
  - `PCM Playback Volume` = `144`
  - `Capture Switch` = `on`
  - `Capture Volume` = `12`

### Dependencies
- Depends on `HiFi.conf` path correctness and parseability.
- Depends on ALSA controls existing with exact names, including `PCM Playback Volume` (not referenced in `HiFi.conf` but initialized here).

### Integration role
Acts as the entrypoint UCM profile for this board. ALSA UCM loads this file first, then resolves and uses `HiFi.conf` for device-level behavior.

### Risks
- Boot-time volume defaults are numeric/raw and hardware-dependent; can lead to unexpectedly loud/quiet defaults across codec scale differences.
- Control-name mismatch causes boot sequence failures or partial initialization.
- Only one use case (`HiFi`) is exposed; no alternate scenarios (voice, low-power, etc.) in this file.

### Study notes
- Map raw values (`114`, `144`, `12`) to dB on target codec to assess safety/usability.
- Validate startup behavior when controls are absent or readonly.
- Confirm absolute UCM include path conventions match distro/package layout.

