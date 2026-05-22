# Research: `sources/base-system/bluez/tools/mpris-proxy.c`

## Purpose
`mpris-proxy` bridges BlueZ media player interfaces (`org.bluez.Media*`) to MPRIS interfaces (`org.mpris.MediaPlayer2*`). It exposes each Bluetooth media player as an MPRIS player on the session bus and optionally exports existing desktop MPRIS players back into BlueZ.

## Important Symbols / Config
- Global state: `adapter`, `client`, `obex_client`, `players`, `transports`, `obex_sessions`.
- Core structs:
  - `struct player`: bus name, BlueZ proxies, per-player private DBus connection, optional OBEX session, tracklist.
  - `struct tracklist`: folder proxy + media item proxies.
  - `struct obex_session`: device proxy + OBEX image proxy + PSM/port.
- CLI options:
  - `--export/-e`: export remote MPRIS players into BlueZ (`add_player`/`remove_player` path).
  - `--index/-i`: lock to a specific adapter (`/org/bluez/hciX`).
- DBus registration:
  - Registers `org.mpris.MediaPlayer2`, `.Player`, `.TrackList`, `.Playlists` on per-player private buses.
- Property translation:
  - BlueZ `Status/Repeat/Shuffle/Position/Track` mapped to MPRIS properties.
  - Track metadata normalized to xesam/mpris keys via `parse_track_entry`.
- OBEX cover-art handling:
  - Uses `org.bluez.obex.Client1` and `Image1.Get` to fetch images referenced by `ImgHandle`.

## Dependencies
- GLib main loop (`GMainLoop`, `GSList`, `GOption`).
- BlueZ internal gdbus helpers (`gdbus/gdbus.h`) and raw libdbus iter APIs.
- BlueZ system bus APIs and OBEX service on session bus.

## Integration Role
- Adapts AVRCP-style media control and metadata from Bluetooth devices into desktop MPRIS consumers.
- Emits MPRIS method results/signals (`Seeked`, `TrackAdded`, `TrackRemoved`, `TrackMetadataChanged`) as BlueZ data changes.
- Handles reverse-direction export of external MPRIS players to BlueZ `Media1.RegisterPlayer` when configured.

## Risks / Caveats
- Complex global mutable lists (`players`, `transports`, `obex_sessions`) with many cross-lookups increase lifecycle coupling risk.
- Error handling is mostly best-effort/logging; some failures leave partially configured player state.
- OBEX image file handling writes to temp path with rename-on-complete; stale files and race windows are possible.
- Type conversions (`Position`, volume normalization, metadata variants) depend on BlueZ field formats and may fail silently for unexpected payloads.
- Large function count in one file makes regression impact broad when modifying shared helper logic.

## Study Notes
- Start from `main()` and follow proxy callbacks: `proxy_added`, `proxy_removed`, `property_changed`.
- For control path, trace `player_methods` -> `player_control` -> proxy method call.
- For metadata path, trace `get_track` + `parse_track_entry` + OBEX side path (`obex_get_image_handle`/`obex_get_image`).
- For tracklist/playlist behavior, read `register_tracklist`, `register_item`, and `ChangeFolder/ListItems` callbacks.
