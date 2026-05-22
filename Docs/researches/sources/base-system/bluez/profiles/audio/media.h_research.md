# Research: sources/base-system/bluez/profiles/audio/media.h

## Purpose
Public header for the audio media core in `media.c`. Defines adapter registration APIs, endpoint query helpers, and the local-player callback/control API used by other BlueZ audio modules.

## Important Symbols / Config
- Adapter lifecycle:
  - `int media_register(struct btd_adapter *btd_adapter);`
  - `void media_unregister(struct btd_adapter *btd_adapter);`
- Endpoint helpers:
  - `media_endpoint_get_sep`, `media_endpoint_get_uuid`, `media_endpoint_get_codec`, `media_endpoint_get_delay_reporting`, `media_endpoint_is_broadcast`, `media_endpoint_get_btd_adapter`, `media_endpoint_get_asha`.
- Local player callback contract:
  - `struct local_player_callback` includes status/position/track/settings change hooks and terminal `player_removed` hook.
  - Registration APIs: `local_player_register_callbacks`, `local_player_unregister_callbacks`.
- Local player control/query APIs:
  - Metadata/settings/status/position/duration getters and playback commands (`play/stop/pause/next/previous`).
  - Global watch API for new players: `local_player_register_watch`, `local_player_unregister_watch`.

## Dependencies
- Forward declarations of `struct media_endpoint`, `struct local_player`, `struct btd_adapter`, and conditional `struct a2dp_sep`.
- GLib list types in function signatures (`GList *`).

## Integration Role
- This is the narrow ABI between the media core and sibling audio components (A2DP/BAP/AVRCP-facing code) that need endpoint or player state.
- Abstracts whether A2DP is compiled in: when `HAVE_A2DP` is disabled, `media_endpoint_get_sep` is an inline stub returning `NULL`.

## Risks / Edge Cases
- Callback lifetime is critical: users must unregister callback/watch IDs to avoid stale user_data references.
- Exposes mutable string pointers from internal tables; consumers should treat returned pointers as borrowed and non-owning.

## Study Notes
- Start with this header before `media.c` to map the intended surface area vs. internal complexity.
- The local player APIs reflect a push+pull model (callbacks + getter methods); both are used in the codebase.
