# Research: sources/base-system/bluez/lib/bluetooth/sdp.c

## Purpose
Main BlueZ SDP implementation: record/data model management, PDU encode/decode, synchronous and asynchronous SDP transactions, and session connection logic (local Unix socket and remote L2CAP).

## Important Symbols and Config
- Core constants: `SDP_MAX_ATTR_LEN`, `SDP_LARGE_L2CAP_MTU`, request/response limits from `sdp.h`.
- UUID metadata tables and resolvers: `Protocol[]`, `ServiceClass[]`, `uuid2str`, `sdp_uuid2strn` and variants.
- Data model functions: `sdp_data_alloc(_with_length)`, `sdp_seq_alloc`, `sdp_data_free`, `sdp_attr_add/replace/remove`, `sdp_copy_record`.
- PDU build/parse pipeline: `sdp_gen_pdu`, `sdp_gen_record_pdu`, `sdp_extract_attr`, `sdp_extract_pdu`, `sdp_extract_seqtype`.
- List implementation utilities: append/remove/sorted insert/free and traversal helpers.
- Service record operations: register/update/unregister (binary and structured variants).
- Query APIs: service search, attr request, search+attr request; continuation-state handling.
- Async transaction engine: `struct sdp_transaction`, `sdp_service_*_async`, `sdp_process`, callback dispatch and error tracking.
- Session/connect lifecycle: `sdp_create`, `sdp_connect_local`, `sdp_connect_l2cap`, `sdp_connect`, `sdp_close`.

## Dependencies
- Internal BlueZ headers: `bluetooth.h`, `hci.h`, `hci_lib.h`, `l2cap.h`, `sdp.h`, `sdp_lib.h`.
- Uses socket APIs, select/poll-like timeout behavior, and endian helper functions/macros.

## Integration Role
- Central user-space SDP client/server interaction layer used by profile registration and discovery paths.
- Bridges high-level service record manipulation with low-level binary SDP protocol framing.
- Supplies both blocking APIs and non-blocking callback-driven flows.

## Risks
- Complex manual bounds/length parsing in many branches; parser correctness is security-sensitive.
- Extensive dynamic allocation and nested list ownership can leak or double-free under error paths if modified carelessly.
- ABI/protocol fragility: malformed PDUs, continuation-state misuse, or TID mismatches can break discovery.
- Legacy assumptions remain (local SDP Unix socket path, classic profile workflows).

## Study Notes
- File has three major domains: data model, transport/protocol, and session lifecycle.
- Recommended deep-dive order: data alloc/free model -> PDU serialization -> query flows -> async state machine.
- `sdp_process` is key for continuation-state correctness and callback semantics.
