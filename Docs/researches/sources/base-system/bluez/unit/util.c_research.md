# Research: sources/base-system/bluez/unit/util.c

## Purpose
`unit/util.c` provides shared helper utilities for unit tests around OBEX/GLib socket-driven interactions and assertion diagnostics.

## Important Symbols and Config
- Error domain:
- `test_error_quark()` + `TEST_ERROR` for consistent test error categorization.
- Buffer diagnostics:
- `dump_bytes`, `dump_bufs`, `assert_memequal` for readable expected/actual byte dumps.
- OBEX endpoint setup:
- `create_gobex(fd, transport_type, close_on_unref)` wraps `g_obex_new` over `GIOChannel`.
- `create_endpoints(...)` creates socketpair endpoints and configures stream/packet transport.
- Event loop callbacks:
- `test_timeout` aborts mainloop with timeout error.
- `test_io_cb` executes scripted recv/send steps, validates payloads, updates counters, and terminates on completion/failure.

## Dependencies
- GLib I/O and main loop facilities.
- BlueZ OBEX library (`gobex/gobex.h`).
- Companion header `unit/util.h` (`struct test_data`, constants, prototypes).

## Integration Role
- Centralized scaffolding used by multiple unit tests to avoid repeating transport setup and byte-level assertion logic.
- Enables deterministic socket-based protocol testing with consistent failure reporting.

## Risks
- `test_io_cb` is stateful and assumes correct `recv/send` script indexing; malformed scripts can fail in non-obvious ways.
- Buffer is fixed-size (`char buf[65535]`); oversized data behavior is not stress-tested here.
- Error paths often quit mainloop immediately, which is good for fail-fast but can hide follow-on context.

## Study Notes
- `assert_memequal` + `dump_bufs` is the key debugging aid pattern used across older BlueZ tests.
- `create_endpoints` chooses transport based on socket type, useful when adding new stream vs packet tests.
