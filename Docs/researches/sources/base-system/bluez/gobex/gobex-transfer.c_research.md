# Research: sources/base-system/bluez/gobex/gobex-transfer.c

## Purpose
Implements high-level OBEX transfer state machine for PUT/GET client and server flows, including chunk callbacks, SRM-aware pacing, abort/cancel behavior, and completion dispatch.

## Important symbols/config
- Global transfer registry:
  - `static GSList *transfers` with `struct transfer` entries and monotonically increasing transfer IDs.
- `struct transfer`:
  - tracks op (`PUT/GET`), owning `GObex`, active request ID, registered handler IDs, producer/consumer callbacks, completion callback.
- Client-side entrypoints:
  - `g_obex_put_req(_pkt)`, `g_obex_get_req(_pkt)`.
- Server-side entrypoints:
  - `g_obex_put_rsp()`, `g_obex_get_rsp(_pkt)`.
- Transfer internals:
  - `transfer_response()` handles continuation/success/error and follow-up packet scheduling.
  - `put_get_data()` / `get_get_data()` bridge producer callbacks into BODY/BODY_END framing and SRM behavior.
  - `transfer_abort_req()` handles incoming ABORT request for server transfers.
- Cancellation:
  - `g_obex_cancel_transfer()` chooses abort path, callback reassignment, or direct free.

## Dependencies
- Public core API (`gobex.h`) for send/cancel/request-handler wiring.
- Packet/header helpers for body extraction/building.
- Debug/error conventions from gobex core.

## Integration role
- Sits above packet/core transport layer and provides application-facing transfer APIs with consistent callbacks.
- Couples with SRM logic in `gobex.c` via `g_obex_srm_active()` and request lifecycle semantics.

## Risks
- Uses global transfer list without locking; assumes single-threaded main-loop usage.
- Callback-induced reentrancy is complex (completion callback can remove transfer); code partially guards via `find_transfer()` checks.
- Errors in producer/consumer callbacks can trigger abort paths and queue drops; integration tests should cover negative flows.

## Study notes
- `FIRST_PACKET_TIMEOUT` is longer (60s) than default request timeout, recognizing initial-transfer latency.
- SRM branches significantly alter request/response cadence; this is the highest-complexity area for maintenance.
