# File Research: sources/base-system/bluez/doc/org.bluez.MediaFolder.rst

## Purpose
Documents `org.bluez.MediaFolder1`, the AVRCP browsing/search folder API used by controller-side clients.

## Important Symbols / Config
- Methods: `Search`, `ListItems`, `ChangeFolder`.
- Properties: `NumberOfItems`, `Name`.
- Filters: `Start`, `End`, `Attributes` with media metadata field names.
- Notes include special handling for `/NowPlaying` and search-created virtual folders.

## Dependencies
- Works with media player/item object tree (`MediaPlayer1`, `MediaItem1`).
- CLI usage through `bluetoothctl-player(1)`.

## Integration Role
Provides folder navigation and item enumeration layer for remote media libraries and now-playing queues.

## Risks
- Folder objects may be ephemeral after navigation/search changes.
- Client state can break if it assumes stale item object paths remain valid.

## Study Notes
- Implementers should refresh listings after each folder switch.
- Attribute-filtered listing can reduce D-Bus payload for UI updates.
