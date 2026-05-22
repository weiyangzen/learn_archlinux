# Research: sources/base-system/bluez/profiles/input/hog-lib.h

## Purpose
Public API for the HoG runtime object (`struct bt_hog`) used by the LE input plugin.

## Important Symbols
- Constructors:
  - `bt_hog_new_default(...)`
  - `bt_hog_new(fd, ...)`
- Lifetime: `bt_hog_ref`, `bt_hog_unref`.
- Runtime control:
  - `bt_hog_attach`, `bt_hog_detach`
  - `bt_hog_set_control_point`
  - `bt_hog_send_report`

## Dependencies
- Requires `struct gatt_db` and BlueZ internal GATT/UHID ecosystem via implementation.

## Integration Role
Defines the narrow contract consumed by [`hog.c`] for LE HID profile orchestration.

## Risks
- Header does not document ownership or threading semantics; misuse can cause refcount/lifecycle bugs.
- API exposes raw `void *gatt` attach parameter, relying on caller discipline for type correctness.

## Study Notes
- Pair this header with `hog-lib.c` attach/detach code to understand expected call ordering and force-detach semantics.
