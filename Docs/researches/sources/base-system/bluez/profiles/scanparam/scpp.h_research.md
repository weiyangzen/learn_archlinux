# Research: `sources/base-system/bluez/profiles/scanparam/scpp.h`

## Purpose
Declares the public interface for the SCPP helper object implemented in `scpp.c`.

## Important Symbols And Config
- Opaque type: `struct bt_scpp;`
- Constructor:
  - `bt_scpp_new(void *primary)` expects a `struct gatt_primary`-compatible pointer payload.
- Refcount API:
  - `bt_scpp_ref`, `bt_scpp_unref`.
- Runtime attach/detach API:
  - `bt_scpp_attach(struct bt_scpp *scan, void *gatt)`
  - `bt_scpp_detach(struct bt_scpp *scan)`
- Parameter setters:
  - `bt_scpp_set_interval(...)`
  - `bt_scpp_set_window(...)`

## Dependencies
- Relies on external inclusion context for `bool` and `uint16_t` type definitions.
- Concrete behavior provided entirely by `profiles/scanparam/scpp.c`.

## Integration Role
- Minimal ABI surface separating callers from internal state management.
- Enables callers to create and configure SCPP, bind it to a GATT transport, and manage lifetime safely via refcounting.

## Risks / Edge Cases
- Header itself does not include `<stdbool.h>`/`<stdint.h>`; inclusion order must satisfy these types.
- Uses `void *` for `primary` and `gatt` parameters, reducing compile-time type safety.

## Study Notes
- Clean opaque-handle pattern but intentionally loose typing for cross-module compatibility with legacy BlueZ structures.
- Licensing differs from `scan.c` (`LGPL-2.1-or-later` vs GPL plugin source), which is relevant for reuse boundaries.
