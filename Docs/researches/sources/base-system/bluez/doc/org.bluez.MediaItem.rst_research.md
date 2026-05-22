# File Research: sources/base-system/bluez/doc/org.bluez.MediaItem.rst

## Purpose
Defines `org.bluez.MediaItem1` operations/properties for individual browsed media entries.

## Important Symbols / Config
- Methods: `Play`, `AddtoNowPlaying`.
- Properties: `Player`, `Name`, `Type`, optional `FolderType`, optional `Playable`, `Metadata`.
- Type model: `video`, `audio`, `folder` with metadata field set (title/artist/album/genre/track fields/duration).

## Dependencies
- Nested under media player object paths.
- Consumed by `bluetoothctl-player(1)` and any controller UI.

## Integration Role
Represents actionable media entities and folder entries in AVRCP browsing.

## Risks
- Optional fields depend on `Type`; incorrect assumptions cause client-side parsing errors.
- Method name is `AddtoNowPlaying` (non-standard casing); code generators may need manual mapping.

## Study Notes
- Handle metadata as sparse; remote targets vary greatly in populated fields.
