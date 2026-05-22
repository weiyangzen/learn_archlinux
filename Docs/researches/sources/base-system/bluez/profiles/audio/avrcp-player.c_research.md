# Research: sources/base-system/bluez/profiles/audio/avrcp-player.c

## Purpose
`avrcp-player.c` is an adapter layer that bridges BlueZ local media player abstraction (`local_player`) to AVRCP target-side player registration/event APIs.

## Important Symbols and Configuration
- Core adapter struct: `struct player_link` tracks (`local_player`, `avrcp_player`, callback id).
- Callback bridge table: `static struct avrcp_player_cb avrcp_cb` maps AVRCP operations to local player methods.
- Event relays from local callbacks:
  - `status_changed` -> `AVRCP_EVENT_STATUS_CHANGED`
  - `track_position` -> reached-start/end or seek status sync
  - `track_changed` -> `AVRCP_EVENT_TRACK_CHANGED` + reached-start
  - `settings_changed` -> `AVRCP_EVENT_SETTINGS_CHANGED`
- Lifecycle:
  - `avrcp_player_init` registers local-player watch and allocates queue.
  - `avrcp_player_exit` unregisters watch and tears down registered players.

## Dependencies
- `media.h` local-player APIs (query/control/register callbacks/watchers).
- `avrcp.h` player registration/event emission APIs.
- Shared queue/util + GLib list types.

## Integration Role
- Acts as glue so any local player appearing on an adapter is automatically exposed as an AVRCP target player.
- Keeps remote AVRCP peers synchronized with local status/track/settings changes.

## Risks and Edge Cases
- Event semantics in `track_position` are heuristic (position comparisons and `UINT32_MAX` handling) and could misclassify exotic seek behavior.
- Lifetime coupling across two callback systems (local player + AVRCP player) requires careful destroy ordering; this file handles it via `player_destroy`/`player_removed`.
- `lp_get_uid` returns `0` when track exists and `UINT64_MAX` when absent; uniqueness expectations should be validated against remote expectations.

## Study Notes
- Good entry point for understanding how BlueZ maps media backend abstractions into AVRCP notifications.
- If debugging missing notifications, inspect `local_player_register_callbacks` success and `queue_push_tail(players, p)` path.
