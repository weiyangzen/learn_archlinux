# Research: sources/base-system/bluez/obexd/client/map.c

## Purpose
Primary Message Access Profile (MAP) client implementation: registers `org.bluez.obex.MessageAccess1` and dynamic `org.bluez.obex.Message1` objects, handles folder/message listing, message retrieval/push, status updates, and notification-driven state refresh.

## Important symbols/config
- Profile/feature constants:
  - MAP target UUID bytes (`OBEX_MAS_UUID`), service UUID (`MAS_UUID`).
  - Numerous feature bits (`NOTIFICATION_*`, `BROWSING_FEATURE`, etc.) and SDP-derived type flags (`SDP_MESSAGE_TYPE_*`).
- Core structures:
  - `struct map_data` session-scoped state: message hash table, MAS instance id, supported types/features.
  - `struct map_msg` per-message DBus object with rich metadata and mutable flags (`read/sent/priority/protected/text`).
- Main D-Bus methods (`map_methods`):
  - `SetFolder`, `ListFolders`, `ListMessages`, `ListFilterFields`, `UpdateInbox`, `PushMessage`.
- Dynamic message objects:
  - `map_msg_create()` registers `MAP_MSG_INTERFACE` per handle path.
  - `map_msg_properties` exposes fields and writable status properties (`Read`, `Deleted`).
- Filter parsing:
  - Folder/message filters converted into MAP app params (`MAP_AP_*`) via `parse_*` helpers.
- Notification integration:
  - `set_notification_registration()` issues `x-bt/MAP-NotificationRegistration` and registers event callback.
  - `map_handle_notification()` maps event types to local object changes.
- Driver lifecycle:
  - `map_probe()` parses SDP attributes, enables notification registration, exposes interface.
  - `map_remove()`, `map_init()`, `map_exit()`.

## Dependencies
- Session/transfer layers for all OBEX operations.
- MAP app parameter IDs from `obexd/src/map_ap.h`.
- Event dispatch API (`map-event.h`) and MNS plugin feed.
- GLib hash table + XML parsing via GMarkup.

## Integration role
Acts as high-level MAP client profile on top of generic OBEX session engine; keeps local mirror of message metadata as D-Bus objects for consumers.

## Risks
- Large surface with many parser branches; invalid/unknown filters may fail with generic errors.
- Notification registration is attempted during probe; failure path currently does not abort interface registration.
- Message hash table key uses address of `msg->handle`; safe while object lives but tightly coupled to struct lifetime.
- Read/delete writes create OBEX transfers from property setters; concurrent pending property set state (`msg->pending`) must remain consistent.

## Study notes
- `ListMessages` returns `a{oa{sv}}` where each object path refers to persistent message object.
- Feature negotiation: `map_supported_features()` only sends connect app-params when peer advertises `MAPSUPPORTEDFEATURES_IN_CONNECT_REQUEST`.
