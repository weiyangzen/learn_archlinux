# Research: sources/base-system/bluez/src/sdp-client.c

## Purpose
Implements asynchronous SDP discovery client utilities with lightweight session caching and cancellation support.

## Important symbols/config
- Cache TTL: `CACHE_TIMEOUT` (2 seconds).
- `struct cached_sdp_session`: per `(src,dst)` socket/session + timeout/watch IDs.
- `struct search_context`: tracks request UUID, callback hooks, filter mode, and active watch.
- APIs: `bt_search`, `bt_search_service`, `bt_cancel_discovery`, `bt_clear_cached_session`.
- Parse callback: `search_completed_cb` decodes `SDP_SVC_SEARCH_ATTR_RSP` records and optional service-class filtering.

## Dependencies
- SDP libs: `sdp_connect`, `sdp_process`, `sdp_service_search_attr_async`, `sdp_extract_pdu`.
- GLib event loop and BlueZ timeout helper.

## Integration role
Used by higher layers (notably external profile connect flow) to resolve remote RFCOMM channel/PSM and profile metadata.

## Risks
- Cache reuse window is small but can hide transport state races if socket disconnect timing is unusual.
- Failure paths depend on callback ownership discipline (`destroy` hook usage).

## Study notes
- `bt_search` vs `bt_search_service`: latter enforces returned record service-class UUID match.
- `bt_cancel_discovery` only finds pending context by `(src,dst)` pair; concurrent UUID-specific searches share cancellation scope.
