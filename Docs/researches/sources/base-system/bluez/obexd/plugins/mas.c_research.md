# Research: sources/base-system/bluez/obexd/plugins/mas.c

## Purpose
Implements MAP Message Access Server (MAS): folder listing, message listing retrieval, message fetch, status updates, inbox update, and notification registration surfaces.

## Important symbols/config
- `struct mas_session`: request state, backend handle, in/out app-params, output buffer, completion flags.
- `get_params()`: decodes OBEX application parameters via `g_obex_apparam_decode`.
- Callback-driven async assembly:
  - `get_folder_listing_cb()` builds folder-listing XML.
  - `get_messages_listing_cb()` builds `MAP-msg-listing` XML entries.
  - `get_message_cb()` appends message body chunks.
- `any_get_next_header()`: emits response application parameters once.
- MIME map includes handlers for MAP-specific mimetypes (`x-bt/MAP-msg-listing`, `x-bt/messageStatus`, etc.).

## Dependencies
- `messages.h` backend abstraction (dummy/tracker implementations).
- OBEX map app-param constants (`map_ap.h`) and gobex app-param codec.
- OBEX MIME/service driver registries.

## Integration role
- Registers service `OBEX_MAS` and a family of MIME handlers bound to MAS target UUID.
- Delegates mailbox semantics to `messages_*` backend, handling protocol framing and XML/AP params.

## Risks
- `notification_registration_open()` uses `if (O_RDONLY)` instead of testing `oflag`; appears to be a logic bug that always rejects operation.
- Several MAP features are placeholders (`message_notification_filter_open` TODO).
- Asynchronous state/reset correctness is critical; aborted flows rely on `messages_abort`.

## Study notes
- MAS core is mostly protocol translation; message store capabilities are backend-dependent.
- Response timing heavily uses `-EAGAIN` contract for chunked/asynchronous delivery.
