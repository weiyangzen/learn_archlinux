# Research: sources/base-system/bluez/unit/test-avrcp.c

## Purpose
Comprehensive AVRCP control+browsing protocol test driver. It scripts PDU exchanges for both CT/TG roles and verifies command handling, metadata/browsing semantics, notification behavior, pass-through commands, and continuing-response behavior.

## Important Symbols / Config
- `struct test_pdu` supports flags: `fragmented`, `continuing`, `browse`.
- Macros: `raw_pdu`, `brs_pdu`, `frg_pdu`, `cont_pdu`, `define_test`.
- `struct context` maintains control fd and browsing fd/watchers plus `avrcp` session.
- Role handlers:
  - `control_ind` (TG-side behavior): capability, PAS, metadata, notifications, addressed/browsed player, folder operations, play/search/now-playing.
  - `control_cfm` (CT-side confirmations): notification/volume/folder-item callbacks.
- `test_client` triggers API calls conditionally by `test_name`.
- `main` registers a large TP catalog: `MPS`, `MCN/CB`, `MCN/SRC`, `MCN/NP`, `PAS`, `MDI`, `NFY`, `INV`, `BGN`, `VLH`, `PTH`, `RCR`, plus dummy connection tests.

## Dependencies
- GLib mainloop + assertions.
- BlueZ unit libs: `unit/avctp.h`, `unit/avrcp-lib.h`.
- Shared test/util/logging infra.
- POSIX sockets; dual `socketpair` setup for control and browsing channels.

## Integration Role
- Serves as protocol conformance regression suite for AVRCP message encoding/decoding and API choreography.
- Verifies split control-plane and browsing-plane packet handling.
- Exercises negative cases: invalid PDU/event/parameters, invalid UID/source semantics, continuing/abort response behavior.

## Risks / Observations
- Very large monolithic file and test table; maintenance cost is high.
- Logic dispatch via string comparisons (`g_str_equal(context->data->test_name, ...)`) is fragile.
- Duplicate/near-duplicate test labels can be confusing (e.g., mixed CB/NP naming in some entries).

## Study Notes
- Understand harness first: `create_context`, `test_handler`, `browse_test_handler`, `send_pdu`.
- Then map `control_ind` functions to AVRCP PDU families.
- Use comment blocks in `main` as section map; they align with Bluetooth qualification intents.
