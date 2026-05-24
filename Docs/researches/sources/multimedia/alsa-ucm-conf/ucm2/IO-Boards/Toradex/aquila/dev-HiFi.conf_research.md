# Research: sources/multimedia/alsa-ucm-conf/ucm2/IO-Boards/Toradex/aquila/dev-HiFi.conf

Source group: `group-022929-b7f5af71f512`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/IO-Boards/Toradex/aquila/dev-HiFi.conf`

**Purpose**
- Defines `HiFi`-mode device-level behavior for Toradex Aquila dev carrier audio endpoints.
- Exposes two UCM devices: playback (`Headphones`) and capture (`Mic`).

**Important symbols / configuration**
- `SectionDevice."Headphones"`
  - `EnableSequence`: `cset "name='Headphone Switch' on"`
  - `DisableSequence`: `cset "name='Headphone Switch' off"`
  - `Value`:
    - `PlaybackPCM "hw:${CardId}"`
    - `PlaybackVolume "Headphone Volume"`
    - `PlaybackSwitch "Headphone Switch"`
- `SectionDevice."Mic"`
  - `EnableSequence`: `cset "name='Capture Switch' on"`
  - `DisableSequence`: `cset "name='Capture Switch' off"`
  - `Value`:
    - `CapturePCM "hw:${CardId}"`
    - `CaptureVolume "Capture Volume"`
    - `CaptureSwitch "Capture Switch"`

**Dependencies**
- ALSA UCM2 parser semantics (`SectionDevice`, `EnableSequence`, `Value` keys).
- Runtime ALSA controls must exist with exact names:
  - `Headphone Switch`, `Headphone Volume`, `Capture Switch`, `Capture Volume`.
- `${CardId}` variable must be provided by the selected card context.

**Integration role**
- Included by the top-level Aquila `dev.conf` as the `HiFi` use-case payload.
- Provides per-device toggles and maps logical UCM devices to low-level mixer controls and PCM node.

**Risks**
- Highly name-sensitive: any codec/driver control-name mismatch breaks enable/disable or volume wiring.
- Uses plain `hw:${CardId}` (no device index suffix), which assumes default device mapping is correct.
- No explicit jack-detect or conflict management; simultaneous route assumptions depend on driver defaults.

**Study notes**
- This file is minimal and reusable across multiple SoMs by relying on generic control names.
- Good candidate to compare against board-specific variants when debugging missing controls or silent capture/playback.

---

## `sources/multimedia/alsa-ucm-conf/ucm2/IO-Boards/Toradex/aquila/dev.conf`

**Purpose**
- Top-level UCM profile entry for Toradex Aquila dev carrier board.
- Declares syntax version, available use case(s), and boot-time mixer initialization.

**Important symbols / configuration**
- `Syntax 4`: opts into UCM syntax level 4 behavior.
- `SectionUseCase."HiFi"`
  - `File "/IO-Boards/Toradex/aquila/dev-HiFi.conf"`
  - `Comment "Default"`
- `BootSequence` sets initial state:
  - `Headphone Volume` to `50%`
  - `Left Capture Inverting Mux` to `IN1L`
  - `Right Capture Inverting Mux` to `IN1R`
  - `Capture Volume` to `31`

**Dependencies**
- Depends on referenced use-case file path being valid in UCM data tree.
- Requires ALSA controls for mux and gain names exactly as declared.
- Assumes codec supports those capture input mux endpoints (`IN1L/IN1R`).

**Integration role**
- Entry point profile that UCM clients load for this board/card.
- Establishes baseline mixer state before device-level sequences from `dev-HiFi.conf` are applied.

**Risks**
- Fixed capture mux choices may be wrong on some SoM/codec combinations despite shared carrier board.
- `Capture Volume 31` is raw-step style (not `%`), potentially non-portable across codecs with different ranges.
- Boot sequence failures can leave partially initialized audio paths without explicit fallback handling.

**Study notes**
- Key interoperability point for “same carrier, different SoC/codec” promise is control-name compatibility.
- If bring-up fails, first verify `amixer controls` names/ranges and adjust BootSequence constants accordingly.

