# Research: sources/multimedia/alsa-ucm-conf/ucm2/NXP/iMX8X/Toradex/colibri-imx8x/colibri-imx8x.conf

Source group: `group-022986-ccd460ce60d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/NXP/iMX8X/Toradex/colibri-imx8x/HiFi.conf`

### Purpose
Defines the `HiFi` device-level UCM behavior for Toradex Colibri iMX8X: one playback endpoint (`Headphones`) and one capture endpoint (`Mic`), including mixer toggles and exposed ALSA UCM values.

### Important symbols / configuration
- `SectionDevice."Headphones"`
  - `EnableSequence`: `Headphone Playback Switch` -> `on`
  - `DisableSequence`: `Headphone Playback Switch` -> `off`
  - `Value`:
    - `PlaybackPCM "hw:${CardId}"`
    - `PlaybackSwitch "Headphone Playback Switch"`
    - `PlaybackVolume "Headphone Playback Volume"`
- `SectionDevice."Mic"`
  - `EnableSequence`: `Capture Switch` -> `on`
  - `DisableSequence`: `Capture Switch` -> `off`
  - `Value`:
    - `CapturePCM "hw:${CardId}"`
    - `CaptureVolume "Capture Volume"`
    - `CaptureSwitch "Capture Switch"`

### Dependencies
- ALSA UCM2 parser and syntax for `SectionDevice`, `EnableSequence`, `Value`.
- Underlying ALSA control names must exist exactly:
  - `Headphone Playback Switch`, `Headphone Playback Volume`, `Capture Switch`, `Capture Volume`.
- `${CardId}` variable resolution from parent UCM context.

### Integration role
Acts as the use-case payload referenced by the board-level `colibri-imx8x.conf` `SectionUseCase."HiFi"`. Provides the actionable per-device control mapping that audio policy layers use.

### Risks
- Hardcoded mixer control names are fragile across kernel/codec driver changes.
- Only headphone + mic paths are declared; no explicit speaker/line variants here.
- If `hw:${CardId}` points to an unexpected PCM, routing may silently misbehave.

### Study notes
- This file is minimal and declarative: no conditionals, no jack-detect logic.
- Good candidate for comparing with other i.MX8X board UCMs to identify common control naming patterns.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/NXP/iMX8X/Toradex/colibri-imx8x/colibri-imx8x.conf`

### Purpose
Top-level UCM profile for the Colibri iMX8X card: declares syntax version, registers the `HiFi` use case file, and applies boot-time mixer defaults.

### Important symbols / configuration
- `Syntax 4`
- `SectionUseCase."HiFi"`
  - `File "/NXP/iMX8X/Toradex/colibri-imx8x/HiFi.conf"`
  - `Comment "Default"`
- `BootSequence` sets startup mixer state:
  - `Headphone Playback Switch` -> `on`
  - `Headphone Playback Volume` -> `114`
  - `PCM Playback Volume` -> `144`
  - `Capture Switch` -> `on`
  - `Capture Volume` -> `12`

### Dependencies
- Depends on valid path to `HiFi.conf`.
- Requires ALSA controls listed in `BootSequence` to exist (including `PCM Playback Volume`, which is not declared in `HiFi.conf` device values but is still set globally at boot).
- Requires UCM syntax v4 support in the stack.

### Integration role
Entry point UCM file for this machine profile; binds policy-visible use case name (`HiFi`) to implementation and enforces initial codec/card gain/switch defaults at boot.

### Risks
- Startup volumes are fixed numeric values; may be too loud/quiet depending on codec scale and hardware revision.
- Mismatch risk if control names differ from runtime ALSA control map.
- Comment says “Toradex Apalis iMX8” while path is `colibri-imx8x`; this may cause maintenance confusion.

### Study notes
- `BootSequence` complements `EnableSequence` in `HiFi.conf`: boot establishes baseline, per-device sequences handle runtime open/close state.
- Validate real dB mapping of `114/144/12` before assuming safe defaults.

