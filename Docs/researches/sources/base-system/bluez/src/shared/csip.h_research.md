# Research: sources/base-system/bluez/src/shared/csip.h

## Purpose
Declares CSIP session API, callback contracts, SIRK encryption/type controls, and registration hooks for attached/detached and ready notifications.

## Important Symbols and Config
- Opaque `bt_csip` plus SIRK type enum (`BT_CSIP_SIRK_ENCRYPT`, `BT_CSIP_SIRK_CLEARTEXT`).
- Callback types for lifecycle/debug/encryption/SIRK handling.
- Public APIs: `bt_csip_new/ref/unref`, `attach/detach`, `set_sirk/get_sirk`, session registration, ready registration, debug/user-data accessors.

## Dependencies
- Includes `src/shared/io.h`; relies on ATT/GATT forward declarations from wider BlueZ headers.
- Implemented by `csip.c`.

## Integration Role
Public profile facade for coordinated-set features used by higher policy/role code.

## Risks
- Encryption callback contract is strict (`uint8_t k[16]` in/out), so caller mistakes can leak wrong key material.

## Study Notes
- API supports both local server provisioning and remote client synchronization in one object model.
