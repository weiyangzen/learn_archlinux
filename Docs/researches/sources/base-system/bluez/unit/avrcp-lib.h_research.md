# Research: `sources/base-system/bluez/unit/avrcp-lib.h`

## Purpose
AVRCP library public header: command/event/status constants, callback interface structures for target/controller behavior, and exported request/response APIs for AVRCP control and browsing features.

## Important symbols and configuration
- PDU IDs for control + browsing (`AVRCP_GET_CAPABILITIES`, `AVRCP_SET_BROWSED_PLAYER`, `AVRCP_SEARCH`, etc.).
- Notification event constants up to `AVRCP_EVENT_VOLUME_CHANGED`.
- Status/error codes and feature flags (`AVRCP_FEATURE_BROWSING`, `AVRCP_FEATURE_MULTIPLE_PLAYERS`).
- Control indication callbacks (`avrcp_control_ind`) for inbound requests.
- Confirmation callbacks (`avrcp_control_cfm`) for replies to outbound requests.
- Exported API groups:
  - session lifecycle (`avrcp_new`, `avrcp_shutdown`, browsing connect)
  - controller requests (`avrcp_get_play_status`, `avrcp_set_volume`, ...)
  - target responses (`*_rsp` family)

## Dependencies
- Requires AVCTP constants/types transitively (`AVC_CTYPE_*`, passthrough opcodes).
- Uses `struct iovec`, boolean types, and user callbacks.

## Integration role
Primary contract consumed by higher-level bridge code (`avrcp.c`) and any in-tree AVRCP profile logic.

## Risks and edge cases
- Very broad API surface; partial implementation in callers can produce many unsupported-command paths.
- Mixed control and browsing responses require matching transaction/transport contexts.

## Study notes
- The header encodes AVRCP coverage breadth and is useful as a checklist for implemented/unsupported HAL operations.
- Keep track of event/code combinations for notification callback semantics.
