# Research: sources/base-system/bluez/src/sdpd.h

## Purpose
Shared declarations for SDP daemon modules (request, server, service, database).

## Important symbols/config
- `sdp_req_t`: canonical request context (peer/device addresses, socket, MTU, opcode, payload pointers).
- Continuation cleanup and handlers: `sdp_cstate_cleanup`, `handle_request`, `handle_internal_request`.
- Record DB APIs and timestamp access.
- Built-in record registration APIs.
- Server flags: `SDP_SERVER_COMPAT`, `SDP_SERVER_CENTRAL`.

## Dependencies
- Includes core Bluetooth SDP types.

## Integration role
Contract header wiring together all `sdpd-*` compilation units.

## Risks
- Changes to `sdp_req_t` layout ripple across all request-path modules.

## Study notes
- `set_fixed_db_timestamp` exists for deterministic testing or reproducible DB-state behavior.
