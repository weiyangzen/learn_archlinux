# timeout-glib.c Research

## Purpose
GLib-backed implementation of shared timeout interface.

## Important Symbols and Config
- `struct timeout_data` stores callback/destroy/user data.
- `timeout_add()` uses `g_timeout_add_full` with millisecond interval.
- `timeout_add_seconds()` uses `g_idle_add_full` when timeout is zero, otherwise `g_timeout_add_seconds_full`.
- `timeout_callback()` returns `TRUE` only when user callback returns true, preserving GLib repeat semantics.

## Dependencies
- GLib main context and source APIs.
- `timeout.h` function signatures.

## Integration Role
Used when BlueZ components run under GLib main loop.

## Risks and Edge Cases
- `timeout_remove()` destroys source found in default context only (`NULL` context), which assumes standard context usage.

## Study Notes
- Closely matches intuitive "return true to repeat" timer behavior.
