# Research: sources/base-system/bluez/src/shared/csip.c

## Purpose
Implements Coordinated Set Identification Profile (CSIP) session logic and CSIS GATT service handling for both local publication and remote discovery/read.

## Important Symbols and Config
- Primary structures: `bt_csip`, `bt_csip_db`, `bt_csis`, `csis_sirk`, callback registries.
- Global registries: `csip_db`, `csip_cbs`, `sessions` queues.
- Local service setup: `sirk_new` creates CSIS + CAS included-service topology and characteristic callbacks.
- Remote flow: `bt_csip_attach` discovers CSIS service/characteristics and reads SIRK/size/rank.
- Ready model: idle callback + `bt_csip_ready_register` queue.
- Public APIs include `bt_csip_set_sirk`, `bt_csip_get_sirk`, attach/detach, debug, register/unregister.

## Dependencies
- BlueZ shared stack: `att`, `gatt-db`, `gatt-server`, `gatt-client`, `queue`, `util`.
- Declares crypto include, but encryption path is caller-provided callback (`bt_csip_encrypt_func_t`).

## Integration Role
Acts as profile-level mediator between coordinated-set data model and underlying GATT transport/state machine.

## Risks
- Hardcoded `SIRK` macro indicates test/prototype bias; production configuration should externalize secrets.
- Lock write callback accepts writes without state transition logic (currently returns success unconditionally).
- Global queues imply process-wide state; misuse across multiple adapters/sessions can be subtle.

## Study Notes
- Service creation adds CAS (`0x1853`) and includes CSIS; good reference for composed service modeling in BlueZ DB APIs.
- Remote characteristic discovery compares UUIDs via `bt_uuid_cmp` and reads values immediately.
