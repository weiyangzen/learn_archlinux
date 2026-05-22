# Research: sources/base-system/bluez/profiles/deviceinfo/dis.h

## Purpose
This header defines the public API for the `bt_dis` Device Information Service helper object used to read and report PNP ID information.

## Important Symbols And Config
- Opaque type: `struct bt_dis;`
- Constructors:
- `bt_dis_new(struct gatt_db *db)`
- `bt_dis_new_primary(void *primary)`
- Lifetime API:
- `bt_dis_ref(...)`
- `bt_dis_unref(...)`
- Transport binding API:
- `bt_dis_attach(struct bt_dis *dis, void *gatt)`
- `bt_dis_detach(struct bt_dis *dis)`
- Notification contract:
- `typedef void (*bt_dis_notify)(uint8_t source, uint16_t vendor, uint16_t product, uint16_t version, void *user_data);`
- `bt_dis_set_notification(...)`

## Dependencies
- Relies on external declarations/types at include site:
- `bool`, `uint8_t`, `uint16_t`
- `struct gatt_db`
- Does not include those headers directly, so consumers must include proper standard/BlueZ headers first.

## Integration Role
- Provides a small stable interface boundary separating users from internal ATT/GATT mechanics in `dis.c`.
- Enables ownership-safe use through explicit ref/unref and attach/detach semantics.

## Risks And Edge Cases
- Uses `void *` for `primary` and `gatt` parameters, reducing compile-time type safety.
- Header does not self-contain required type includes, so include-order mistakes can surface as compile issues.
- API documents behavior only implicitly through names; callers must inspect `dis.c` for detailed lifecycle expectations.

## Study Notes
- This is intentionally minimal and opaque; all behavioral detail lives in `dis.c`.
- Compare with plugin direct integration (`deviceinfo.c`) to understand when callers choose API abstraction vs direct service scan/read.
