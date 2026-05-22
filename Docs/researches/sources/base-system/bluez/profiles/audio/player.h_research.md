# Research: sources/base-system/bluez/profiles/audio/player.h

## Purpose
Declares the controller/player API and callback contract implemented in `player.c`, including player/item/folder enums, mutation functions, and async completion entry points.

## Important Symbols / Config
- Enums:
  - `player_item_type_t` (`AUDIO`, `VIDEO`, `FOLDER`, `INVALID`).
  - `player_folder_type_t` (`MIXED`, `TITLES`, `ALBUMS`, `ARTISTS`, etc.).
- Backend callback vtable `media_player_callback`:
  - Transport controls + AVRCP key events.
  - Browsing calls (`list_items`, `change_folder`, `search`, `play_item`, `add_to_nowplaying`, `total_items`).
- Lifecycle and state APIs:
  - `media_player_controller_create`, `media_player_destroy`, `media_player_set_*`, creation of folder/item nodes.
  - Completion functions for async methods and browse operations.

## Dependencies
- Uses GLib `GSList` in list completion signature.
- References opaque `struct media_player` and `struct media_item`.

## Integration Role
- Primary integration point for components that expose concrete media/AVRCP backends to BlueZ D-Bus clients.
- Separates D-Bus object behavior from backend transport logic via callbacks and completion methods.

## Risks / Edge Cases
- Implementers must ensure callback+completion pairing; missing completion leaves client methods pending.
- Several callbacks share similar parameters (`path`, `uid`), so backend misrouting is possible without strict path/UID discipline.

## Study Notes
- Treat this header as the contract checklist when implementing or reviewing a new media backend.
