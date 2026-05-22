# Research: `sources/base-system/bluez/profiles/battery/bas.h`

## Purpose
Public header for the BAS helper object used by BlueZ battery profile components built on `GAttrib`.

## Important symbols and configuration
- Forward declaration: `struct bt_bas;`
- Constructors/lifetime:
  - `bt_bas_new(void *primary)`
  - `bt_bas_ref(struct bt_bas *bas)`
  - `bt_bas_unref(struct bt_bas *bas)`
- Link to ATT transport:
  - `bt_bas_attach(struct bt_bas *bas, void *gatt)`
  - `bt_bas_detach(struct bt_bas *bas)`

## Dependencies
- Relies on `bool` type visibility from including C unit headers (not included directly in this header).
- API intentionally uses `void *` for primary service and gatt handle, requiring callers to supply correct BlueZ internal types.

## Integration role
- Defines the narrow external contract for `bas.c`.
- Hides internal struct layout and request/callback machinery, enforcing opaque-handle usage.

## Risks and edge cases
- Type erasure via `void *` weakens compile-time safety and can permit wrong-type calls.
- Header does not include `<stdbool.h>` itself, so include-order assumptions exist for translation units.

## Study notes
- This is a thin ABI surface: lifecycle + attach/detach only.
- All behavior (discovery, notification, error handling) is intentionally internal to implementation file.
