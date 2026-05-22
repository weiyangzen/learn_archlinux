# Research: sources/base-system/bluez/src/sdpd-request.c

## Purpose
Implements SDP server-side PDU request parsing/dispatch for search, attribute retrieval, combined search+attr, and local register/update/remove operations.

## Important symbols/config
- Continuation machinery: `sdp_cont_state_t`, `sdp_cont_info_t`, `cstates`, `sdp_cstate_*` helpers.
- Core parsers: `extract_des` (UUID/attr-id sequence extraction), `extract_attrs`.
- Request handlers: `service_search_req`, `service_attr_req`, `service_search_attr_req`.
- Top-level dispatcher: `process_request` used by `handle_request` and `handle_internal_request`.
- Error/status handling follows SDP error codes (`SDP_INVALID_*`).

## Dependencies
- SDP DB/service functions from `sdpd.h` modules.
- L2CAP socket metadata via `getsockopt` for MTU sizing.
- BlueZ SDP encode/decode helpers (`sdp_extract_seqtype`, `sdp_append_to_buf`, etc.).

## Integration role
Primary protocol engine for inbound SDP traffic from remote L2CAP clients and local UNIX/IPC clients.

## Risks
- Complex continuation-state correctness is critical; mismatched opcode/timestamp or size math yields protocol errors.
- Manual buffer math and pointer advancement is dense and regression-prone.

## Study notes
- Request validation explicitly cross-checks SDP PDU payload length versus parsed structure.
- Local-only opcodes are gated by `req.local` to protect registration APIs from remote use.
