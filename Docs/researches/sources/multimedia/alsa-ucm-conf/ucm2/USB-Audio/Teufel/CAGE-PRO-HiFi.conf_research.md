# Research: sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Teufel/CAGE-PRO-HiFi.conf

Source group: `group-023054-d88848569952`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Teufel/CAGE-PRO-HiFi.conf`

### Purpose
Defines the `HiFi` device-level routing/profile details for Teufel CAGE PRO USB audio in ALSA UCM2, splitting endpoints into chat vs game playback paths.

### Important symbols / configuration
- `SectionDevice."Headset"` (`Comment "Chat"`):
  - `PlaybackPCM "hw:${CardId},0"`
  - `PlaybackMixerElem "PCM"`
  - `CapturePCM "hw:${CardId},0"`
  - `CaptureMixerElem "Mic"`
  - `CaptureChannels 1` (forces mono mic capture)
- `SectionDevice."Headphones"` (`Comment "Game"`):
  - `PlaybackPCM "hw:${CardId},1"`
  - `PlaybackMixerElem "PCM,1"` (uses mixer control instance/index `,1`)

### Dependencies
- ALSA UCM2 parser and semantics (`SectionDevice`, `Value`, `${CardId}` substitution).
- Underlying USB ALSA card must expose:
  - PCM device `0` (chat playback + mic capture)
  - PCM device `1` (game playback)
  - mixer elems named `PCM`, `PCM,1`, and `Mic`.

### Integration role
Acts as the concrete per-usecase device map consumed by the parent `CAGE-PRO.conf` `HiFi` use case. Desktop/session audio managers using UCM can present/select these logical endpoints.

### Risks
- Fragile to kernel/device descriptor changes (PCM indices or mixer element names).
- `CaptureChannels 1` may conflict with apps expecting stereo input.
- No explicit fallback behavior if `PCM,1` or `Mic` controls are absent.

### Study notes
- Clear intentional dual-stream model: chat on PCM 0, game on PCM 1.
- `PlaybackMixerElem "PCM,1"` indicates multi-instance control naming pattern worth checking against `amixer` output when debugging.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/Teufel/CAGE-PRO.conf`

### Purpose
Top-level UCM profile entry for Teufel CAGE PRO that binds the card to a single `HiFi` use case configuration file.

### Important symbols / configuration
- `Comment "Lautsprecher Teufel GmbH CAGE PRO"`: human-readable card/profile label.
- `SectionUseCase."HiFi"`:
  - `Comment "Default"`
  - `File "/USB-Audio/Teufel/CAGE-PRO-HiFi.conf"`: delegates actual device routing to the companion file.

### Dependencies
- Requires UCM include path resolution to locate `/USB-Audio/Teufel/CAGE-PRO-HiFi.conf`.
- Depends directly on that referenced file being valid and installed.

### Integration role
Entry point profile for this hardware in the `alsa-ucm-conf` tree; declares available use case(s) and links to detailed per-device definitions.

### Risks
- If file path changes or packaging omits the referenced file, the profile breaks.
- Only one use case (`HiFi`) is defined; no alternate modes/fallback profiles.

### Study notes
- Minimal wrapper design: separation between use case declaration and detailed endpoint mapping is intentional and maintainable.
- SPDX tags show recent addition/ownership metadata (2025, Harald Sitter).

