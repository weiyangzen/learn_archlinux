# Research: sources/base-system/bluez/profiles/audio/avrcp.h

## Purpose
`avrcp.h` declares the AVRCP-facing public API and protocol constants used by other BlueZ audio modules to register players, emit AVRCP events, and control volume.

## Important Symbols and Configuration
- Enumerations as macros for:
  - Player settings/values (`AVRCP_ATTRIBUTE_*`, `AVRCP_EQUALIZER_*`, `AVRCP_REPEAT_MODE_*`, etc.)
  - Media metadata IDs (`AVRCP_MEDIA_ATTRIBUTE_*`)
  - Playback status values (`AVRCP_PLAY_STATUS_*`)
  - Notification events (`AVRCP_EVENT_*`)
- `struct avrcp_player_cb` callback interface exposes control/settings/metadata/status hooks required by AVRCP core.
- Exported APIs:
  - `avrcp_register_player`, `avrcp_unregister_player`, `avrcp_player_event`
  - `avrcp_set_volume`
  - Reject helpers (`avrcp_handle_vendor_reject`, `avrcp_browsing_general_reject`)
  - Init/exit and target-player lookup helpers.

## Dependencies
- Depends on BlueZ device/adapter types and GLib list/destroy callback types.
- Implemented primarily by `avrcp.c`, used by player and media integration code.

## Integration Role
- Contract boundary for media-side components to integrate with AVRCP without direct protocol parsing.
- Ensures events and callbacks share canonical event IDs/status codes across modules.

## Risks and Edge Cases
- Macros are protocol ABI-like values; accidental edits can break wire compatibility.
- Callback contract assumes implementers provide coherent state strings/metadata keys expected by `avrcp.c` mapping logic.

## Study Notes
- Keep this header and `avrcp.c` mapping helpers (`attr_to_str`, `metadata_to_str`, status converters) aligned when extending attributes/events.
