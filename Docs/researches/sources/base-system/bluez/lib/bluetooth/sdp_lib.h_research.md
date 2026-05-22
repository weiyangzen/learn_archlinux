# Research: sources/base-system/bluez/lib/bluetooth/sdp_lib.h

## Purpose
Public API declaration header for BlueZ SDP library: list helpers, session handling, sync/async queries, record construction/update, UUID utilities, and parse/generate helpers.

## Important Symbols and Config
- Generic list API and callback typedefs: `sdp_list_*`, `sdp_list_func_t`, `sdp_free_func_t`, `sdp_comp_func_t`.
- Session API: `sdp_connect`, `sdp_create`, `sdp_close`, `sdp_process`, async callback registration.
- Query APIs: `sdp_service_search_req`, `sdp_service_attr_req`, `sdp_service_search_attr_req` plus async counterparts.
- Record lifecycle: alloc/free/register/update/unregister APIs.
- Data/attribute API: `sdp_data_alloc`, `sdp_attr_add_new`, `sdp_set_*`, `sdp_get_*` functions.
- UUID API: create/compare/convert/extract/string conversions.
- Utility inline wrappers for common attrs and list operations.
- Flags: record flags (`SDP_RECORD_PERSIST`, `SDP_DEVICE_RECORD`) and connect flags (`SDP_RETRY_IF_BUSY`, etc.).

## Dependencies
- Includes `bluetooth/bluetooth.h`, `bluetooth/hci.h`, and types from `sdp.h`.

## Integration Role
- Stable boundary for application/daemon use of SDP features without directly relying on `sdp.c` internals.
- Encodes expected memory/ownership patterns in API signatures and comments.

## Risks
- Mixed inline wrappers and raw APIs can hide ownership expectations for list/record nodes.
- Async API requires explicit event-loop integration and error retrieval discipline (`sdp_get_error`).

## Study Notes
- Most behavior references are implemented in `sdp.c`; header comments are useful for calling protocol and constraints.
