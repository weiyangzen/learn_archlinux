# Research: sources/multimedia/alsa-ucm-conf/ucm2/IO-Boards/Toradex/verdin/dahlia-HiFi.conf

Source group: `group-022931-052ec026ea8c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/IO-Boards/Toradex/verdin/dahlia-HiFi.conf`

**Purpose**
Defines the `HiFi` device-level behavior for the Toradex Verdin Dahlia carrier board: playback via headphones and capture via mic.

**Important symbols / configuration**
- `SectionDevice."Headphones"`  
  - `EnableSequence`: `Headphone Switch` -> `on`  
  - `DisableSequence`: `Headphone Switch` -> `off`  
  - `Value`: `PlaybackPCM "hw:${CardId}"`, `PlaybackVolume "Headphone Volume"`, `PlaybackSwitch "Headphone Switch"`
- `SectionDevice."Mic"`  
  - `EnableSequence`: `Capture Switch` -> `on`  
  - `DisableSequence`: `Capture Switch` -> `off`  
  - `Value`: `CapturePCM "hw:${CardId}"`, `CaptureVolume "Capture Volume"`, `CaptureSwitch "Capture Switch"`

**Dependencies**
- ALSA UCM2 parser and runtime.
- Mixer controls must exist exactly as named (`Headphone Switch`, `Capture Switch`, etc.).
- `${CardId}` must resolve to the active ALSA card.

**Integration role**
Included by `dahlia.conf` as the `HiFi` use-case file; provides per-device routing/switch semantics used when the use case is activated.

**Risks**
- Strict control-name coupling: any codec/driver rename breaks sequences.
- No fallback devices/routes if mic/headphone controls are absent.

**Study notes**
- Good example of minimal UCM device sections using only switch/volume bindings.
- Compare with board variants to see what changes per hardware generation.

---

## `sources/multimedia/alsa-ucm-conf/ucm2/IO-Boards/Toradex/verdin/dahlia.conf`

**Purpose**
Top-level UCM profile for Verdin Dahlia board: declares syntax version, maps `HiFi` use case, and applies boot-time mixer defaults.

**Important symbols / configuration**
- `Syntax 4`
- `SectionUseCase."HiFi"` -> `File "/IO-Boards/Toradex/verdin/dahlia-HiFi.conf"`, `Comment "Default"`
- `BootSequence`:
  - `Headphone Volume` = `50%`
  - `Left Capture Inverting Mux` = `IN1L`
  - `Right Capture Inverting Mux` = `IN1R`
  - `Capture Volume` = `31`

**Dependencies**
- Depends on included `dahlia-HiFi.conf`.
- Boot controls/mux names must match actual codec controls.

**Integration role**
Entry point profile selected by ALSA UCM for this board; initializes safe defaults before/alongside use-case activation.

**Risks**
- Wrong mux targets (`IN1L/IN1R`) can silently route wrong/empty capture path.
- Fixed capture gain (`31`) may clip/noise on some hardware revisions.
- Comment text references “Apalis family” despite path/filename being `verdin` (documentation drift risk).

**Study notes**
- BootSequence here is more input-path specific than in `dev.conf`; indicates board-specific analog routing requirements.

---

## `sources/multimedia/alsa-ucm-conf/ucm2/IO-Boards/Toradex/verdin/dev-HiFi.conf`

**Purpose**
Device-level `HiFi` config for Verdin Development Carrier Board, limited to headphone playback controls.

**Important symbols / configuration**
- `SectionDevice."Headphones"` only.
  - Enable/disable `Headphone Switch`
  - `PlaybackPCM "hw:${CardId}"`
  - `PlaybackVolume "Headphone Volume"`
  - `PlaybackSwitch "Headphone Switch"`

**Dependencies**
- ALSA controls for headphone path must exist.
- `${CardId}` substitution by UCM runtime.

**Integration role**
Included by `dev.conf` as its `HiFi` content; exposes only playback device semantics.

**Risks**
- No microphone/capture section, so capture may be unmanaged by this profile.
- Same strict dependency on control naming.

**Study notes**
- This is a stripped-down variant relative to Dahlia; likely reflects reduced/unfinished capture routing support on this carrier profile.

---

## `sources/multimedia/alsa-ucm-conf/ucm2/IO-Boards/Toradex/verdin/dev.conf`

**Purpose**
Top-level UCM profile for Verdin Development Carrier Board with a single `HiFi` use case and simple boot default.

**Important symbols / configuration**
- `Syntax 4`
- `SectionUseCase."HiFi"` -> `File "/IO-Boards/Toradex/verdin/dev-HiFi.conf"`, `Comment "Default"`
- `BootSequence`: `Headphone Volume` = `50%`

**Dependencies**
- Depends on `dev-HiFi.conf`.
- Requires `Headphone Volume` control on target card.

**Integration role**
UCM entry profile for dev carrier; minimal initialization then delegates behavior to included `HiFi` file.

**Risks**
- Minimal boot setup may be insufficient for capture/input paths.
- Comment again says “Apalis family,” which conflicts with `verdin` location (maintenance confusion).

**Study notes**
- Useful baseline profile for understanding minimal valid UCM board config: one use case + one boot control.

