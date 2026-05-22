# Research: sources/base-system/bluez/src/shared/micp.c

## Purpose
Implements Microphone Control Profile behavior around MICS GATT service: local attribute server pieces plus remote client attach/read/notify flow.

## Important symbols/config
- Core structs: `bt_micp`, `bt_mics`, `bt_micp_db`, pending/notify/ready callback structs.
- Mute state handling: constants `MICS_NOT_MUTED/MUTED/DISABLED`, read/write callbacks.
- Service creation: `mics_new` adds MICS service, mute characteristic, CCC.
- Session/event APIs: `bt_micp_register`, `bt_micp_ready_register`, `bt_micp_attach/detach`.

## Dependencies
- ATT/GATT DB/client/server helpers.
- Shared queues/timeouts/util and `micp.h` contracts.

## Integration role
Provides reusable MIC control subsystem for LE audio products requiring mute state synchronization.

## Risks
- Some paths assume `micp->rdb` is present (`micp_get_mics`), making null-layout scenarios fragile.
- `mics_mute_write` branches are dense; protocol-error mapping correctness is maintenance-sensitive.

## Study notes
- On successful mute writes, notifies subscribers via `gatt_db_attribute_notify`.
- Uses idle callback to signal “ready” after characteristic discovery/initial reads.
