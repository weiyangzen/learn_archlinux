# Research: sources/base-system/bluez/profiles/audio/avrcp.c

## Purpose
`avrcp.c` is BlueZ's main AVRCP implementation for both Target (TG) and Controller (CT) roles. It handles AV/C vendor-dependent PDUs, passthrough commands, browsing PDUs, SDP records, session lifecycle, player management, and volume/event synchronization.

## Important Symbols and Configuration
- Protocol constants:
  - AVRCP PDUs (`AVRCP_GET_CAPABILITIES`, `AVRCP_REGISTER_NOTIFICATION`, `AVRCP_GET_FOLDER_ITEMS`, etc.)
  - Status codes (`AVRCP_STATUS_*`), packet types, feature bits (`AVRCP_FEATURE_*`)
  - Version gates (`AVRCP_CT_VERSION`, `AVRCP_TG_VERSION`)
- Core structs:
  - `struct avrcp_server` (per-adapter registrations, players, sessions)
  - `struct avrcp` (per-device AVCTP session state, TG/CT data, handlers)
  - `struct avrcp_data` (role-specific remote capability state)
  - `struct avrcp_player` (local or remote-player model and browsing state)
- Handler tables and dispatch:
  - `passthrough_handlers`, `control_handlers`, `browsing_handlers`
  - `handle_vendordep_pdu`, `handle_browsing_pdu`, `avrcp_handle_event`
- TG-side capabilities:
  - Notification registration/storage (`registered_events`, transaction map)
  - Metadata/settings/status response builders
- CT-side features:
  - Query/playback control requests, setting changes, list/browse/search/play-item flows
  - Player discovery/parsing (`avrcp_get_media_player_list_rsp`, feature parsing)
- Plugin/profile wiring:
  - `avrcp_target_profile`, `avrcp_controller_profile`
  - `BLUETOOTH_PLUGIN_DEFINE(avrcp, ...)`

## Dependencies
- AVCTP transport/control layer (`avctp.h`) for command transport and callbacks.
- BlueZ service/profile/dbus framework (`profile.h`, `service.h`, `control.h`, `player.h`, `transport.h`).
- SDP APIs for record registration and remote capability extraction.
- Media abstraction for local and controller-facing players/items/folders.

## Integration Role
- Central coordination point between Bluetooth AVRCP wire protocol and BlueZ media/control services.
- Registers SDP records, reacts to AVCTP state changes, materializes remote players into local controller objects, and emits local-player state outward as AVRCP events.
- Bridges absolute-volume control with A2DP transport volume primitives.

## Risks and Edge Cases
- Very stateful dual-role logic: TG and CT paths coexist and can interleave on one session; regression risk is high in event/transaction handling.
- Fragmented metadata handling via `pending_pdu` requires strict continuation/abort semantics.
- Browsing responses parse variable-length payloads; length validation exists but malformed peers still demand robust fuzz coverage.
- Multiple asynchronous channels (control, browsing, timers) can race during connect/disconnect or addressed-player changes.
- Feature/version gates are numerous; capability mismatches may cause silent no-op behavior if not instrumented.

## Study Notes
- Recommended reading order: session/state plumbing -> vendordep control handlers -> notification loop -> browsing handlers -> CT command helpers -> profile/plugin registration.
- Key debug anchors: `registered_events`, `transaction_events[]`, `session->pending_pdu`, `player->p` (pending list op), and `browsing_id/timer`.
- For interoperability issues, inspect the version/feature checks before each command path (`avrcp_volume_supported`, browsing feature bits, category support).
