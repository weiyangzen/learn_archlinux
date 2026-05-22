# Research: sources/base-system/bluez/unit/test-mgmt.c

## Purpose
Unit test for BlueZ shared management (`mgmt`) client behavior using a local socketpair-backed fake controller endpoint. Validates command send/response flow, event registration, unregister logic, and object destruction behavior.

## Important Symbols / Config
- `struct context`: owns `GMainLoop`, fd, `struct mgmt *`, server source, action handlers.
- `enum action`: `ACTION_PASSED`, `ACTION_IGNORE`, `ACTION_RESPOND` controls fake-server handling of incoming frames.
- `struct handler`: expected command bytes and optional response bytes/status.
- Flow functions: `create_context`, `add_action`, `check_actions`, `server_handler`, `execute_context`.
- Test entrypoints: `test_command`, `test_response`, `test_event`, `test_event2`, `test_unregister_all`, `test_unregister_index`, `test_destroy`.
- Test vectors: `command_test_{1,2,3}` and `event_test_1`.

## Dependencies
- GLib main loop and GTest (`g_test_add_data_func`).
- BlueZ mgmt protocol headers (`bluetooth/mgmt.h`) and shared wrapper API (`src/shared/mgmt.h`).
- UNIX `socketpair`/read/write for byte-level protocol simulation.

## Integration Role
- Ensures `src/shared/mgmt` correctly marshals commands and dispatches callbacks.
- Verifies handler unregister behavior and safe teardown when `mgmt_unref` occurs in callback path.
- Covers both successful and error status responses (e.g., invalid index).

## Risks
- Packet matching is strict byte-level; protocol extension fields can require fixture updates.
- Event tests rely on manual frame injection and ordering; race/order assumptions may hide timing issues not seen in production HCI paths.
- Uses single-threaded main loop model only.

## Study Notes
- Useful minimal reference for building fake mgmt endpoints.
- Distinguishes “command accepted write path” from “response callback semantics” with separate tests.
