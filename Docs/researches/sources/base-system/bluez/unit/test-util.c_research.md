# Research: sources/base-system/bluez/unit/test-util.c

## Purpose
`test-util.c` validates utility macros/helpers from `src/shared/util.h`, mainly cleanup attributes/macros and `MIN/MAX` behavior.

## Important Symbols and Config
- `test_cleanup_free`: verifies `_cleanup_free_` auto-free behavior across scopes and null pointers.
- `CLEANUP_FREEFUNC(bdaddr_t, free)` + `test_cleanup_type`: validates typed cleanup helper (`_cleanup_type_`) with Bluetooth address allocation/format helpers.
- `test_cleanup_fd`: validates `_cleanup_fd_` descriptor cleanup semantics.
- `test_min_max`: basic macro correctness for `MIN`/`MAX`.

## Dependencies
- BlueZ shared util macros; BlueZ tester framework.
- Bluetooth address helpers from `bluetooth/bluetooth.h`.
- Intentionally avoids including `glib.h` to prevent macro conflicts with `MIN/MAX`.

## Integration Role
- Fast unit check ensuring low-level memory/file-descriptor cleanup conventions remain reliable across codebase.
- Protects a common coding style used in many BlueZ components.

## Risks
- Mostly smoke-level checks; does not stress misuse patterns (double-close, ownership transfer, aliasing).
- Assertions are synchronous and simple; platform/compiler-specific attribute behavior beyond this scope may still regress.

## Study Notes
- Useful canonical examples for using `_cleanup_free_`, `_cleanup_fd_`, and `_cleanup_type_` in BlueZ code.
- Confirms why BlueZ avoids `glib.h` in some util tests due to macro namespace collisions.
