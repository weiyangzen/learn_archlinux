# tmap.c Research

## Purpose
Implements Telephony and Media Audio Profile (TMAP) helper for both client-side discovery/reads and server-side TMAS database exposure.

## Important Symbols and Config
- `struct bt_tmap` stores refcount, optional `bt_gatt_client`, TMAS DB refs, ready callback, and debug hooks.
- Client path: `bt_tmap_attach()` scans TMAS service and reads role characteristic (`TMAP_ROLE_CHRC_UUID`).
- Server path: `bt_tmap_add_db()` adds TMAS service and read-only role characteristic to local DB.
- Role management: `bt_tmap_get_role()`, `bt_tmap_set_role()` with `BT_TMAP_ROLE_MASK` filtering.
- Global `instances` queue indexes active tmap objects by db.

## Dependencies
- BlueZ ATT/GATT stack (`gatt-db`, `gatt-client`, `gatt-server`), `queue`, `util`.
- Bluetooth UUID constants from `bap.h` (`TMAS_UUID`, characteristic UUIDs).

## Integration Role
Bridges TMAP state into shared BlueZ object model, supporting both remote-role reading and local-role advertising.

## Risks and Edge Cases
- `bt_tmap_set_role()` is no-op for client-attached objects (server-only mutation).
- Instance tracking is global; improper ref/unref can leak queue entries.

## Study Notes
- Service active state is tied to role being non-zero, so role configuration directly affects service exposure.
