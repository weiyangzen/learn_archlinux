# Research: sources/base-system/bluez/obexd/client/bip.c

## Purpose
Implements OBEX BIP-AVRCP client driver and `org.bluez.obex.Image1` D-Bus interface for retrieving image properties, full images, and thumbnails.

## Important symbols/config
- Driver/interface constants:
  - `IMAGE_INTERFACE="org.bluez.obex.Image1"`, `IMAGE_UUID`, BIP target UUID bytes.
  - OBEX header tags: `IMG_HANDLE_TAG=0x30`, `IMG_DESC_TAG=0x71`.
- D-Bus methods (`bip_avrcp_methods`):
  - `Properties(handle)` async -> parses and returns `aa{sv}` metadata.
  - `Get(file, handle, properties)` -> returns transfer object.
  - `GetThumbnail(file, handle)` -> returns transfer object.
- Core logic:
  - `parse_get_image_dict()` parses request dict keys `pixel`, `encoding`, `transformation`, `maxsize`.
  - `get_image()` constructs XML image-descriptor payload (`IMG_DESC_*`) and sends via OBEX header.
  - `image_properties_complete_cb()` reads transfer contents and delegates parsing/verification to `bip-common` helpers.
- Lifecycle:
  - `bip_init()` obtains DBus connection and registers `obc_driver bip_avrcp`.
  - `bip_exit()` unregisters and releases connection.

## Dependencies
- Session/transfer abstractions: `obc_session_queue`, `obc_transfer_get`, `obc_transfer_add_header`, `obc_transfer_create_dbus_reply`.
- `bip-common.c` validation/parsing and D-Bus serialization helpers.
- Gobex header builders (`g_obex_header_new_unicode`, `g_obex_header_new_bytes`).

## Integration role
Registered by `client_manager_init()` module table. Activated when session service is `BIP-AVRCP`/UUID match; exposes per-session Image1 operations.

## Risks
- Accepts and propagates `maxsize` in parser but does not encode it into descriptor/app params; may not satisfy all peers expecting it.
- Uses manual DBus iterator parsing with limited type branching; malformed dictionaries fail fast but error detail is coarse.
- Descriptor XML generation trusts validated strings; transformations are single-token via `parse_transform` (not full list).

## Study notes
- `Properties` is async: method returns later via stored DBus message ref after transfer completion.
- Defaults empty strings for missing `pixel`/`encoding` in `parse_get_image_dict()`.
