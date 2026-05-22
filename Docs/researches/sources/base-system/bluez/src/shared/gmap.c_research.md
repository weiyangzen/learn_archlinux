# Research: sources/base-system/bluez/src/shared/gmap.c

## Purpose
Implements Generic Media Access Profile (GMAP/GMAS) helper object for BlueZ: supports client-side attachment/readout of remote GMAS characteristics and server-side creation/publication of local GMAS service data in a `gatt_db`.

## Important symbols/config
- Core structs: `bt_gmap`, `bt_gmas_db`, `bt_gmas_attr`.
- Singleton-like registry: static `instances` queue used by `bt_gmap_find`.
- Client path: `bt_gmap_attach` + GATT DB service/char scan + async value reads.
- Server path: `bt_gmap_add_db`, `gmap_init_service`, `gmap_update_chrc`, setters `bt_gmap_set_role/features`.

## Key behavior
- Role controls which feature characteristics exist; role reduction can trigger full service rebuild.
- Service exposure is activation-based: `gatt_db_service_set_active(service, role != 0)`.
- Feature packing/unpacking uses shift/mask constants from `gmap.h`.

## Dependencies
- `gatt-db`, `gatt-client`, UUID helpers, queue/timeout/util.

## Integration role
Acts as profile-specific convenience layer on top of generic GATT primitives for both central and peripheral use cases.

## Risks / edge cases
- `instances` is global mutable state; improper lifecycle handling can cause stale lookups.
- Server-side role changes may remove/recreate attributes, invalidating prior attribute pointers.
- Client reads are best-effort; missing/invalid values are logged but do not hard-fail object creation.

## Study notes
- Read in two passes: "client attach/read" then "local service publish"; the file intentionally co-locates both directions.
