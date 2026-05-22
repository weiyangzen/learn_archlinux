# Research: sources/base-system/bluez/src/shared/ccp.c

## Purpose
Implements BlueZ Call Control Profile (CCP) client/server scaffolding around Generic Telephone Bearer Service (GTBS) characteristics, including local DB registration and remote notification attachment.

## Important Symbols and Config
- Core objects: `bt_ccp`, `bt_ccp_db`, `bt_ccs`, pending read state (`bt_ccp_pending`).
- Service construction: `ccs_new` creates GTBS and many related characteristics/CCC descriptors.
- Attachment helpers: `bt_ccp_*_attach` per characteristic, mostly read current value then register notify.
- Discovery loop: `foreach_ccs_service`/`foreach_ccs_char` maps remote UUIDs to tracked attributes.
- Public APIs: `bt_ccp_new/ref/unref`, `bt_ccp_attach/detach`, `bt_ccp_set_debug`, `bt_ccp_set_event_callbacks`.

## Dependencies
- BlueZ shared layers: `att`, `gatt-db`, `gatt-server`, `gatt-client`, `queue`, `util`.
- Bluetooth UUID constants from included BlueZ headers (`GTBS_UUID`, characteristic UUID macros).

## Integration Role
Provides CCP session object used by higher telephony features to bind a GATT client to call-state related attributes and subscribe for updates.

## Risks
- Many notify callbacks are TODO placeholders; behavior is structurally wired but business logic is incomplete.
- Some characteristic assignments/naming appear easy to misread (e.g., call state/control point wiring); requires validation against spec mapping.
- `bt_ccp_attach` assumes `ccp->rdb` exists; misuse with null remote DB would crash.

## Study Notes
- Local GATT server exposure is extensive but mostly returns placeholder values and write errors.
- Pending request queue tracks async read operations for cleanup consistency.
