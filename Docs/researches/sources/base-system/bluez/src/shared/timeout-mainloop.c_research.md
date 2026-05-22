# timeout-mainloop.c Research

## Purpose
Implements timeout abstraction on top of BlueZ internal `mainloop` timeout APIs.

## Important Symbols and Config
- `struct timeout_data` carries callback, destroy, original timeout ms.
- `timeout_callback()` repeats timer by calling `mainloop_modify_timeout()` only when user callback returns true.
- `timeout_add_seconds()` converts seconds to milliseconds via multiplication.

## Dependencies
- `mainloop.h` timeout functions (`add`, `modify`, `remove`).
- `util.h` allocation macro `new0`.

## Integration Role
Default backend for non-GLib tools that use BlueZ internal loop.

## Risks and Edge Cases
- Timeout IDs are `int` internally, exported as `unsigned int`; negative add failure must be checked by caller (`0` means failure).

## Study Notes
- Semantics align with glib backend (repeat depends on callback true).
