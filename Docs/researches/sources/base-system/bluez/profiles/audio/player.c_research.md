# Research: sources/base-system/bluez/profiles/audio/player.c

## Purpose
Implements `org.bluez.MediaPlayer1`, `org.bluez.MediaFolder1`, and `org.bluez.MediaItem1` objects for controller-side playback, browsing, and item metadata. Also provides completion hooks used by transport/control layers to satisfy async D-Bus method calls.

## Important Symbols / Config
- Main interfaces:
  - Player: transport controls (`Play`, `Pause`, `Next`, AVRCP key `Press/Hold/Release`) and properties (status, track, settings).
  - Folder: `Search`, `ListItems`, `ChangeFolder`, folder name/item count.
  - Item: `Play`, `AddtoNowPlaying`, metadata, type/folder-type/playable.
- Core structs:
  - `media_player`: status/position timer, settings/track maps, folders/scope/playlist/search trees, pending property-set operations.
  - `media_folder`: parent/subfolder/item lists and in-flight DBus message pointer.
  - `media_item`: path/name/type/uid/playable/metadata.
- Async/pending handling:
  - `pending_req` list tracks property set operations initiated by D-Bus property writes.
  - Completion helpers: `media_player_list_complete`, `media_player_search_complete`, `media_player_change_folder_complete`, `media_player_play_item_complete`, `media_player_total_items_complete`.
- Exported constructor/destructor and mutators:
  - `media_player_controller_create`, `media_player_destroy`, `media_player_set_*` family, folder/item creation APIs.

## Dependencies
- D-Bus and GLib hash/list/timer primitives.
- BlueZ dbus-common/error utilities for reply/error construction.
- Public callback vtable from `player.h` (`media_player_callback`) to delegate actual backend behavior.

## Integration Role
- This file is the generic D-Bus façade; backend-specific modules inject behavior via `media_player_set_callbacks()`.
- Converts backend updates into D-Bus property changes and converts incoming D-Bus control calls into callback invocations.
- Manages browse-tree object paths and object lifetime so remote clients can navigate media hierarchy consistently.

## Risks / Edge Cases
- Multiple async operations are serialized per-folder via `folder->msg`; mis-ordered completion can deadlock pending requests.
- Settings update logic relies on string equality and delayed completion from backend; mismatch between requested/returned values returns NotSupported.
- Folder navigation enforces one-level up/down constraint for `ChangeFolder`; incorrect UID/path mapping can produce InvalidArguments.
- Memory/lifetime complexity is high (nested folders/items + DBus object registration). Leaks or use-after-free risk exists if destroy order changes.

## Study Notes
- For control path debugging, follow: D-Bus method -> callback vtable -> completion helper.
- For metadata bugs, inspect key normalization in `append_track` / `append_metadata` and `media_player_set_metadata` UTF-8 normalization.
- Position handling uses wall clock timer deltas; reported position diverges if backend updates are sparse.
