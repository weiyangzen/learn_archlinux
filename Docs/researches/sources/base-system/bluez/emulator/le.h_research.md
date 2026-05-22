# Research: sources/base-system/bluez/emulator/le.h

## Purpose
Tiny public interface for LE controller emulator object lifetime management.

## Important Symbols / Config
- `struct bt_le` opaque type.
- Lifecycle/refcount API: `bt_le_new`, `bt_le_ref`, `bt_le_unref`.

## Dependencies
- `stdbool.h`.

## Integration Role
Used by `main.c` and potentially tests to instantiate LE-only emulated controllers.

## Risks
- No behavioral APIs exposed; callers rely on side effects through VHCI and underlying transports.

## Study Notes
- Intentionally minimal, all functionality resides in `le.c`.
