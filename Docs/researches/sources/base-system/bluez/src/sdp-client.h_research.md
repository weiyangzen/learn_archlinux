# Research: sources/base-system/bluez/src/sdp-client.h

## Purpose
Public interface for asynchronous SDP search/cancel operations.

## Important symbols/config
- Callback signatures: `bt_callback_t`, `bt_destroy_t`.
- APIs:
  - `bt_search` (general search-attr)
  - `bt_search_service` (service-class constrained)
  - `bt_cancel_discovery`
  - `bt_clear_cached_session`

## Dependencies
- Uses BlueZ `bdaddr_t`, `uuid_t`, and SDP list types.

## Integration role
Allows other modules to perform non-blocking remote SDP queries without directly managing SDP socket state.

## Risks
- Callers must own lifetime of `user_data` correctly via optional destroy callback.

## Study notes
- `flags` parameter passes through to `sdp_connect` behavior, enabling caller-tuned transport options.
