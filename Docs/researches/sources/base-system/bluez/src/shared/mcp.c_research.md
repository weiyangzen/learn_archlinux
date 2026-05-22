# Research: sources/base-system/bluez/src/shared/mcp.c

## Purpose
Combined implementation of Media Control Server (MCS) and Media Control Client (MCP) over GATT for LE Audio media control profiles.

## Important symbols/config
- Server-side state: `struct bt_mcs`, `struct bt_mcs_db`, per-ATT `struct bt_mcs_session`.
- Client-side state: `struct bt_mcp`, per-service `struct bt_mcp_service`, pending ops `struct bt_mcp_pending`.
- Command tables: `mcs_command[]`, `mcs_playing_orders[]` map opcode/support/state transitions.
- Server APIs: `bt_mcs_register/unregister`, `bt_mcs_changed`, `bt_mcs_set_media_state`.
- Client APIs: `bt_mcp_attach/detach`, `bt_mcp_* command wrappers`, listener registration.

## Dependencies
- GATT DB/client/server helpers (`gatt-db`, `gatt-client`, `gatt-server`).
- Shared utilities (`queue`, `util`, `timeout`), MCS constants (`mcs.h`), MCP API (`mcp.h`).

## Integration role
Implements both local media control exposure and remote media control consumption in one module; central in LE Audio control-plane behavior.

## Risks
- Pending command completion matching by opcode (`match_pending_op`) can be ambiguous if multiple same-op commands are inflight.
- Large multifunction file mixes server/client concerns, increasing regression surface.
- Heavy async callback graph requires strict lifetime discipline (listeners, notify IDs, pending queue).

## Study notes
- Server marks per-session “changed during long read” to return `BT_MCS_ERROR_VALUE_CHANGED_DURING_READ_LONG`.
- Client re-reads characteristics when notification payload likely truncated to MTU-3.
