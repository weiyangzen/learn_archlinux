# Research: sources/multimedia/alsa-ucm-conf/ucm2/NXP/iMX6/Toradex/colibri-imx6/colibri-imx6.conf

Source group: `group-022981-5e83efc0614c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/NXP/iMX6/Toradex/colibri-imx6/HiFi.conf`

**Purpose**
Defines UCM2 device-level behavior for the `HiFi` use case on Toradex Colibri iMX6, specifically one playback endpoint (`Headphones`) and one capture endpoint (`Mic`).

**Important symbols / configuration**
- `SectionDevice."Headphones"`
  - `EnableSequence`: `cset "name='Headphone Playback Switch' on"`
  - `DisableSequence`: `... off`
  - `Value`:
    - `PlaybackPCM "hw:${CardId}"`
    - `PlaybackSwitch "Headphone Playback Switch"`
    - `PlaybackVolume "Headphone Playback Volume"`
- `SectionDevice."Mic"`
  - `EnableSequence`: `cset "name='Capture Switch' on"`
  - `DisableSequence`: `... off`
  - `Value`:
    - `CapturePCM "hw:${CardId}"`
    - `CaptureVolume "Capture Volume"`
    - `CaptureSwitch "Capture Switch"`

**Dependencies**
- ALSA UCM2 parser and semantics (`SectionDevice`, `EnableSequence`, `Value` keys).
- Mixer controls must exist on the target codec/card:
  - `Headphone Playback Switch/Volume`
  - `Capture Switch/Volume`
- Runtime substitution variable `${CardId}` must resolve correctly.

**Integration role**
This file is the per-device mapping consumed by a higher-level use-case file (`colibri-imx6.conf`), enabling policy managers (PulseAudio/PipeWire via ALSA UCM) to expose and toggle headphone/mic paths.

**Risks**
- Hard-coded control names are brittle across kernel/driver naming differences.
- No alternate devices/routes; only headphone + mic are modeled.
- Assumes `hw:${CardId}` direct device is valid for both playback and capture.

**Study notes**
- Good minimal UCM2 example: device sections + explicit enable/disable mixer toggles.
- Check card mixer with `amixer scontrols`/`scontents` when porting to variant boards.

---

### `sources/multimedia/alsa-ucm-conf/ucm2/NXP/iMX6/Toradex/colibri-imx6/colibri-imx6.conf`

**Purpose**
Top-level UCM2 profile entry for Colibri iMX6: declares syntax version, links `HiFi` use case file, and applies boot-time mixer defaults.

**Important symbols / configuration**
- `Syntax 4`: selects UCM syntax version.
- `SectionUseCase."HiFi"`
  - `File "/NXP/iMX6/Toradex/colibri-imx6/HiFi.conf"`
  - `Comment "Default"`
- `BootSequence` sets initial mixer state:
  - `Headphone Playback Switch on`
  - `Headphone Playback Volume 114`
  - `PCM Playback Volume 144`
  - `Capture Switch on`
  - `Capture Volume 12`

**Dependencies**
- Depends on `HiFi.conf` at the specified absolute UCM include path.
- Mixer controls referenced in `BootSequence` must exist and accept numeric ranges used.
- ALSA stack must support `Syntax 4`.

**Integration role**
Acts as the board profile root: UCM loader starts here, then enters `HiFi.conf` for device definitions; `BootSequence` establishes a known startup audio state before user/session policy interactions.

**Risks**
- Fixed numeric volumes may be too loud/quiet depending on codec scaling; potential clipping or low capture gain.
- `PCM Playback Volume` is set here but not referenced in `HiFi.conf` device `Value`; split control responsibility may confuse maintenance.
- Absolute include path must match install layout exactly.

**Study notes**
- Demonstrates common UCM pattern: lightweight root file + separate use-case file.
- When debugging initialization issues, compare `BootSequence` controls against actual control names/ranges on deployed kernel/codec build.

